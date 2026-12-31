"""The version matrix. `uv run nox` runs everything except the browsers; `uv run nox -t django-6.1` runs one Django."""

import json
import os
import shutil
from pathlib import Path

import nox

nox.options.default_venv_backend = "uv"
nox.options.sessions = ["lint", "tests", "lowest", "package"]

# Every combination that the Django release itself supports.
MATRIX = [
    ("5.2", "3.10"),
    ("5.2", "3.11"),
    ("5.2", "3.12"),
    ("5.2", "3.13"),
    ("5.2", "3.14"),
    ("6.0", "3.12"),
    ("6.0", "3.13"),
    ("6.0", "3.14"),
    ("6.1", "3.12"),
    ("6.1", "3.13"),
    ("6.1", "3.14"),
    ("6.1", "3.15"),
    ("5.2", "pypy3.11"),
]


def install(session: nox.Session, *groups: str, django: str = "") -> None:
    """The built package, and the groups of `pyproject.toml`."""
    project = nox.project.load_toml("pyproject.toml")
    session.install(*([f"django~={django}.0"] if django else []), *nox.project.dependency_groups(project, *groups))
    # Always build it again: uv does not notice changes in the sources.
    session.install("--reinstall-package", project["project"]["name"], ".")


@nox.session
@nox.parametrize(
    ("django", "python"),
    [nox.param(d, p, id=f"django={d}, python={p}", tags=["pypy" if "pypy" in p else f"django-{d}"]) for d, p in MATRIX],
)
def tests(session: nox.Session, django: str) -> None:
    install(session, "test", django=django)
    # Django itself does not start on PyPy while coverage is measured.
    cov = [] if "pypy" in str(session.python) else ["--cov", "--cov-report="]
    session.run(
        *("pytest", "tests", "--ignore=tests/e2e", *cov, *session.posargs),
        env={"COVERAGE_FILE": f".coverage.{django}-{session.python}"},
    )


@nox.session(python="3.10")
def lowest(session: nox.Session) -> None:
    """The oldest versions that `pyproject.toml` allows."""
    project = nox.project.load_toml("pyproject.toml")
    session.install("--resolution=lowest-direct", "--reinstall-package", project["project"]["name"], ".")
    session.install(*nox.project.dependency_groups(project, "test"))
    session.run("pytest", "tests", "--ignore=tests/e2e", *session.posargs)


@nox.session(python="3.14")
def coverage(session: nox.Session) -> None:
    """One report of all the versions that `tests` has run on, in `build/coverage`."""
    folder = Path("build/coverage")
    session.install("coverage>=7.10")
    session.run("coverage", "combine", "--keep")
    session.run("coverage", "html", "--quiet", "--directory", str(folder))
    total = session.run("coverage", "report", "--format=total", silent=True).strip()
    badge = {"schemaVersion": 1, "label": "coverage", "message": f"{total}%", "color": "brightgreen"}
    (folder / "badge.json").write_text(json.dumps(badge), encoding="utf-8")
    session.run("coverage", "report", "--fail-under=95")


@nox.session(python="3.14")
@nox.parametrize(
    ("django", "browser"),
    [("5.2", "chromium"), ("6.1", "chromium"), ("6.1", "firefox"), ("6.1", "webkit")],
)
def e2e(session: nox.Session, django: str, browser: str) -> None:
    """The engines of Chrome, Firefox and Safari."""
    install(session, "test", "e2e", django=django)
    session.run("playwright", "install", *(["--with-deps"] if "CI" in os.environ else []), "--only-shell", browser)
    # Not more browsers than cores: pages would time out.
    workers = ["-n", "auto", "--maxprocesses", "4", "--dist", "load"]
    session.run("pytest", "tests/e2e", *workers, *session.posargs, env={"E2E_BROWSER": browser})


@nox.session(python="3.14")
@nox.parametrize("django", ["5.2", "6.0", "6.1"])
def package(session: nox.Session, django: str) -> None:
    """The wheel in an empty project with production settings. Argument: a wheel that is already built."""
    folder = Path(session.create_tmp())
    for old in ("dist", "project"):
        shutil.rmtree(folder / old, ignore_errors=True)
    if session.posargs:
        [wheel] = session.posargs
    else:
        session.run("uv", "build", "--quiet", "--out-dir", str(folder / "dist"), external=True)
        [wheel] = map(str, (folder / "dist").glob("*.whl"))
    session.install(f"django~={django}.0", wheel)
    script = Path("scripts/check_package.py").resolve()
    project = folder / "project"
    project.mkdir()
    session.run("python", str(script), str(project))


@nox.session(venv_backend="none")
def lint(session: nox.Session) -> None:
    """With the version of ruff in `uv.lock`, as in CI."""
    session.run("ruff", "check", ".")
    session.run("ruff", "format", "--check", ".")

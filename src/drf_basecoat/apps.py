from django.apps import AppConfig


class DRFBasecoatConfig(AppConfig):
    name = "drf_basecoat"
    verbose_name = "REST framework in Basecoat"

    def ready(self) -> None:
        from . import checks  # noqa: F401

# Implementation Plan: Basecoat theme for Django REST framework

**Branch**: `001-drf-theme` | **Date**: 2027-01-01 | **Spec**: [spec.md](./spec.md)

## Summary

A Django app that extends three templates of REST framework, one built stylesheet for each style, a setting and system
checks.

## Technical Context

**Language/Version**: Python 3.10 to 3.15; CSS. The build with Node.js is for developers only

**Dependencies**: Django 5.2 or later, Django REST framework 3.18 or later. Built from the npm package of
Basecoat. Development: uv, nox, ruff, Playwright, axe

**Testing**: pytest with the test client of Django; Playwright in Chromium, Firefox and WebKit

**Constraints**: no Node.js for users, so the built files are committed

## Decisions

| Decision | Reason |
|---|---|
| The HTML stays | Templates of projects build on it, and REST framework changes it often |
| Rules of Basecoat on other class names | The look is that of the library and no imitation |
| Templates that extend their namesakes | Own `api.html` and `login.html` get the look without a change |
| Both markups in one stylesheet | The next version of REST framework must not break the pages |
| Cascade layers | A stylesheet of a project wins with simple selectors |
| No upper limit for versions | A theme must not keep a project from a security update |

## Project Structure

```text
src/drf_basecoat/        the package
frontend/           the build of the stylesheets
example/            an API with every page, in example/states.py
scripts/            pictures, preview, release and the check of the package
tests/              unit, integration, e2e
```

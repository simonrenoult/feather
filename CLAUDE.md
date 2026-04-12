# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Communication

- Be as concise as possible
- No praise
- English only
- Update documentation in `spec/` after any change

## Commands

```bash
uv run manage.py runserver        # start dev server
uv run manage.py makemigrations   # generate migrations
uv run manage.py migrate          # apply migrations
uv run manage.py test             # run all tests
uv run manage.py test clubs       # run tests for a single app
```

## Architecture

Feather is a Django 6 badminton club management application. Use `uv` to run all Python commands (no system `python`).

**Apps** live at the repo root (e.g. `clubs/`), not inside the `feather/` package. `feather/` is the Django project package (settings, root URLconf, wsgi/asgi).

**`clubs`** — first domain app. Models: `Club` (name) → `Member` (FK to Club) and `Team` (FK to Club, M2M to Member).

New apps follow the same pattern: create with `uv run manage.py startapp <name>`, register in `feather/settings.py` `INSTALLED_APPS`, wire URLs into `feather/urls.py`, and add a spec doc under `spec/`.

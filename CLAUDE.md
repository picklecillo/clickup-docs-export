# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

ClickUp to Markdown exporter — reads docs/pages from the ClickUp API and writes them as local markdown files. Has two components:
- `clickup-exporter/` — standalone Python library + CLI
- `export-site/` — Django web UI wrapping the library

Package manager: **UV**. Both components are managed as a UV workspace.

## Commands

```bash
# Install dependencies
make install          # installs both packages
uv sync               # sync workspace deps

# Development
make start-dev        # Django dev server on :8000
make start-dev-css    # Tailwind CSS watch mode (run alongside dev server)

# Export (CLI)
make export           # run the CLI exporter

# Testing
make test             # pytest for both packages
pytest clickup-exporter/tests/  # single package tests

# Linting
ruff check .          # lint
ruff format .         # format

# CSS/Build
make build-css        # compile Tailwind CSS
make build            # build wheel
```

Tests use **pytest-vcr** for recorded HTTP cassettes — API calls in tests are not live.

## Architecture

### Data flow

```
User submits workspace_id + api_token (form or CLI args)
  → Config (builds base URL, auth headers)
  → ClickupReader.read_all_pages()
      ├─ search_docs() — fetches root docs for workspace
      └─ get_doc_pages() — recursively fetches nested pages
  → LocalWriter.write() — writes Page objects to disk
  → tmp/export/{workspace_id}/**/*.md
```

### Core library (`clickup-exporter/src/clickup_exporter/`)

| Module | Role |
|--------|------|
| `cli.py` | CLI entry point (`export` script) |
| `settings/config.py` | `Config` — merges env vars + kwargs, builds API headers |
| `env_config.py` | `EnvConfig` — reads `.env` for `CLICKUP_API_TOKEN` / `workspace_id` |
| `clickup/api_client.py` | `ClickupAPIClient` — wraps ClickUp API v3 HTTP requests |
| `clickup/clickup_reader.py` | `ClickupReader` — orchestrates recursive page fetching |
| `clickup/pages.py` | `Page` dataclass — represents a single ClickUp page |
| `clickup/endpoints.py` | `Endpoints` — API endpoint string constants |
| `writer/local_writer.py` | `LocalWriter` — writes `Page` objects as `.md` files |
| `commands/export.py` | Wires reader → writer for the export command |

### Django app (`export-site/`)

- `apps/export/views.py` — `IndexView` (status display) and `ExportWidgetView` (form POST handler)
- `apps/export/forms.py` — `ExportForm` validates workspace_id (8–10 chars) and api_token (40+ chars)
- `apps/theme/` — Tailwind CSS integration via `django-tailwind`
- Templates use **HTMX** for interactivity; no separate JS build step beyond Tailwind

### Settings layout

`export-site/exportsite/settings/` has `base.py`, `development.py`, `production.py`, and `logging.py`. `DJANGO_SETTINGS_MODULE` selects the environment.

## Known Issues

- Only leaf pages are currently read (nested page traversal incomplete) — tracked in README
- `api_client.py:37` — pagination via `next_cursor` not yet implemented

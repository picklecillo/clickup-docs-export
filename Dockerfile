FROM python:3.11-slim as base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_PROJECT_ENVIRONMENT=/app/.venv

WORKDIR /app

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Copy full workspace so editable installs resolve correctly
# COPY . .

COPY pyproject.toml uv.lock ./

# Install all workspace dependencies (includes gunicorn from root dev group)
RUN uv sync --frozen --no-editable

# Run from export-site/ so dotenv(".env") resolves to /app/export-site/.env
# WORKDIR /app/export-site

# Production stage — no Playwright, assets pre-built (default)
FROM base AS production
RUN apt-get update && apt-get install -y --no-install-recommends nodejs npm && rm -rf /var/lib/apt/lists/*
RUN --mount=type=cache,target=/root/.cache/uv uv sync --frozen --no-dev
COPY . .

# Collect static files using the default development settings,
# which has a built-in SECRET_KEY (no .env required at build time)
RUN export SECRET_KEY=build && uv run --project export-site python export-site/manage.py tailwind install && \
    uv run --project export-site python export-site/manage.py tailwind build && \
    uv run --project export-site python export-site/manage.py collectstatic --noinput

EXPOSE 8000

CMD ["uv", "run", "--project", "export-site", "python", "export-site/manage.py", "runserver", "0.0.0.0:8000"]
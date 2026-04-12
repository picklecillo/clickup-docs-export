FROM python:3.11-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

WORKDIR /app

# Copy full workspace so editable installs resolve correctly
COPY . .

# Install all workspace dependencies (includes gunicorn from root dev group)
RUN uv sync --frozen --no-editable

# Run from export-site/ so dotenv(".env") resolves to /app/export-site/.env
WORKDIR /app/export-site

# Collect static files using the default development settings,
# which has a built-in SECRET_KEY (no .env required at build time)
RUN uv run python manage.py tailwind install && \
    uv run python manage.py tailwind build && \
    uv run python manage.py collectstatic --noinput

EXPOSE 8000

# Requires /app/export-site/.env with at minimum:
#   SECRET_KEY=<your-secret-key>
# Mount it as a volume or bind-mount at runtime.
CMD ["/app/.venv/bin/gunicorn", \
     "--bind", "0.0.0.0:8000", \
     "--workers", "2", \
     "exportsite.wsgi:application"]

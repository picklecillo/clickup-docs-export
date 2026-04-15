#!/bin/sh
set -e

mkdir -p /data/media/exports

uv run python export-site/manage.py migrate --noinput

exec uv run gunicorn exportsite.wsgi:application --bind 0.0.0.0:8000 --workers 1

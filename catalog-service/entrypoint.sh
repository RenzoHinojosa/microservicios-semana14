#!/bin/sh
set -eu
python manage.py migrate --noinput
exec gunicorn catalog_service.wsgi:application --bind 0.0.0.0:8000 --workers 2 --access-logfile -

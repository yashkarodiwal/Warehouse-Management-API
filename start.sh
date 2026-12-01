#!/usr/bin/env bash
set -o errexit

python manage.py migrate --noinput
python manage.py seed_demo
gunicorn config.wsgi:application
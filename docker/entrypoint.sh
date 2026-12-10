#!/bin/bash
set -e

echo "Running migrations"
python ./manage.py migrate

echo "Seeding the database"
python ./manage.py seed

echo "Starting application"
exec "$@"

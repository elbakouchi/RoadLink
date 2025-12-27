#!/bin/sh
# Wait for database to be ready
set -e

echo "Waiting for PostgreSQL to be ready..."

# Wait for database to be ready
while ! python -c "
import os
import psycopg2
from urllib.parse import urlparse

db_url = os.environ.get('DATABASE_URL', 'postgresql://roadlink@db:5432/roadlink')
parsed = urlparse(db_url)
conn = psycopg2.connect(
    host=parsed.hostname,
    port=parsed.port or 5432,
    database=parsed.path[1:],
    user=parsed.username,
    password=parsed.password
)
conn.close()" 2>/dev/null; do
    echo "Waiting for database connection..."
    sleep 2
done

echo "Database is ready, running migrations..."
python manage.py migrate --settings=roadlink.settings
echo "Collecting static files..."
python manage.py collectstatic --noinput --settings=roadlink.settings
echo "Starting Gunicorn server..."
exec gunicorn --bind 0.0.0.0:8000 --workers 3 roadlink.wsgi:application
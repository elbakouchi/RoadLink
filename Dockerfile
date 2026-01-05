# Use Python 3.12 official image (supports Django 5.1.4)
FROM python:3.12-alpine

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    DJANGO_SETTINGS_MODULE=roadlink.settings

# Install system dependencies
RUN apk update && \
    apk add --no-cache \
    postgresql-client \
    postgresql-dev \
    gcc \
    python3-dev \
    musl-dev \
    jpeg-dev \
    zlib-dev \
    libffi-dev \
    cairo-dev \
    pango-dev \
    gdk-pixbuf-dev \
    && rm -rf /var/cache/apk/*

# Create and set the working directory
WORKDIR /app

# Copy requirements first for better Docker layer caching
COPY requirements.txt /app/

# Install Python dependencies
RUN pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy the Django project code into the container
COPY . /app/

# Make startup script executable
COPY wait-for-db.sh /wait-for-db.sh
RUN chmod +x /wait-for-db.sh

# Note: Static files collection and migrations should be run at runtime
# when the database is available, not during build

# Expose the port the application runs on
EXPOSE 8000

# Use gunicorn with a single worker to avoid database connection issues with multiple workers
# For production, increase workers after verifying database connection pool settings
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "1", "--threads", "4", "--timeout", "120", "roadlink.asgi:application"]

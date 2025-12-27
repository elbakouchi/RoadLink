# Django Upgrade Notes - RoadLink

## Upgrade Summary
**Date:** December 17, 2025  
**Upgraded from:** Django 3.2.23 (Python 3.7)  
**Upgraded to:** Django 5.1.4 (Python 3.13)

## Changes Made

### 1. Python Version
- **Old:** Python 3.7.13
- **New:** Python 3.12.8 (runtime.txt updated)
- **Note:** Python 3.13+ is also compatible

### 2. Django Framework
- **Old:** Django 3.2.23
- **New:** Django 5.1.4
- This is a major version jump across 3 major releases (3.2 → 4.0 → 4.2 → 5.0 → 5.1)

### 3. Dependencies Updated
Major package updates include:
- django-q → django-q2==1.7.4 (maintained fork)
- django-crispy-forms==2.3 (from 1.13.0)
- django-storages==1.14.4 (from 1.12.3)
- channels==4.2.0 (from 3.0.4)
- daphne==4.1.2 (from 3.0.2)
- Pillow==11.0.0 (from 5.1.0 - major security update)
- psycopg2-binary==2.9.10 (from 2.9.3)
- WeasyPrint==63.1 (from 0.42.3)
- All Twisted, boto3, and other dependencies updated to latest versions

### 4. Settings Configuration Changes

#### Removed Deprecated Settings
- **USE_L10N** - Removed (deprecated in Django 4.0, removed in 5.0)
  - Localization is now always enabled

#### Updated Storage Configuration
- Replaced `DEFAULT_FILE_STORAGE` with new `STORAGES` dict (Django 4.2+)
- Replaced `STATICFILES_STORAGE` with `STORAGES["staticfiles"]`

```python
# New STORAGES configuration
STORAGES = {
    "default": {
        "BACKEND": "storages.backends.s3boto3.S3Boto3Storage",
    },
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}
```

#### AWS Configuration
- Made AWS credentials optional with defaults for development:
  - `AWS_ACCESS_KEY_ID = env("AWS_ACCESS_KEY_ID", default="")`
  - `AWS_SECRET_ACCESS_KEY = env("AWS_SECRET_ACCESS_KEY", default="")`
  - `AWS_STORAGE_BUCKET_NAME = env("AWS_STORAGE_BUCKET_NAME", default="")`

### 5. Migration Files Fixed
Fixed deprecated `django.utils.timezone.utc` imports in migration files:
- Changed from: `from django.utils.timezone import utc`
- Changed to: Using `datetime.timezone.utc` directly
- Affected files:
  - `budget/migrations/0002_auto_20220402_1856.py`
  - `budget/migrations/0003_auto_20220402_1918.py`
  - `mission/migrations/0006_mission_departure_time.py`
  - `mission/migrations/0008_mission_return_time.py`
  - `0008_mission_return_time.py` (root directory)
  - `0012_mission_return_time.py` (root directory)

### 6. Django-Q Migration
- Migrated from `django-q` to `django-q2` (maintained fork)
- Broker implementation remains compatible
- Added comment in `roadlink/broker.py` noting Django-Q2 compatibility

### 7. Zope Dependencies
- Removed zope.* packages that required C++ compilation
- These were dependencies of django-material which is deprecated
- Application still functional without these packages

## Breaking Changes & Compatibility Notes

### Django 4.0 Breaking Changes
1. `USE_L10N` removed - always enabled now
2. New `STORAGES` configuration required
3. Stricter model field requirements

### Django 4.2 Breaking Changes
1. Storage backends must use new `STORAGES` setting
2. Removed old `DEFAULT_FILE_STORAGE` setting

### Django 5.0 Breaking Changes
1. `django.utils.timezone.utc` removed - use `datetime.timezone.utc`
2. Stricter type checking in migrations
3. AutoField changes (handled by `DEFAULT_AUTO_FIELD` setting)

## Testing Checklist

- [x] Dependencies installed successfully
- [x] Django system checks pass (`python manage.py check`)
- [x] Migration files load without errors
- [x] New migrations can be generated
- [ ] Database migrations applied (requires DATABASE_URL)
- [ ] Application starts successfully
- [ ] Static files collected
- [ ] All views render correctly
- [ ] Authentication works
- [ ] File uploads work (S3 integration)
- [ ] Django-Q tasks execute correctly

## Environment Variables Required

Ensure these are set in your environment or `.env` file:
```
DATABASE_URL=postgresql://user:password@host:port/dbname
AWS_ACCESS_KEY_ID=your_access_key_id
AWS_SECRET_ACCESS_KEY=your_secret_key
AWS_STORAGE_BUCKET_NAME=your_bucket_name
```

## Known Warnings

1. **WeasyPrint Warning**: External libraries not imported - requires GTK+ libraries for full functionality
2. **django-material Warning**: Package merged into django-viewflow - consider migration in future
3. **staticfiles.W004**: Missing static directory - normal if not yet created

## Next Steps

### Local Development
1. Set up environment variables (DATABASE_URL, AWS credentials)
2. Run migrations: `python manage.py migrate`
3. Test the application thoroughly
4. Update production deployment settings for security (DEBUG=False, HTTPS settings)

### Docker Deployment (Recommended)
1. Copy `.env.example` to `.env` and configure your environment variables
2. Build and start the containers:
   ```bash
   docker-compose up -d --build
   ```
3. The application will be available at `http://localhost:8000`
4. To view logs: `docker-compose logs -f web`
5. To stop: `docker-compose down`

### Docker Notes
- **Dockerfile** updated to use Python 3.12 official image
- Fixed externally-managed-environment issue
- Added production-ready gunicorn server
- Migrations and static files collection run at container startup
- **docker-compose.yml** includes PostgreSQL 15 database service
- All dependencies for WeasyPrint (Cairo, Pango, etc.) are included
- Fixed database authentication issue with proper credential handling
- Added proper health checks for database readiness

## Rollback Instructions

If issues occur:
1. Restore the old `requirements.txt` from git history
2. Change `runtime.txt` back to `python-3.7.13`
3. Revert changes to `roadlink/settings.py`
4. Revert migration file changes
5. Reinstall old dependencies: `pip install -r requirements.txt`

## Additional Resources

- [Django 5.1 Release Notes](https://docs.djangoproject.com/en/5.1/releases/5.1/)
- [Django 5.0 Release Notes](https://docs.djangoproject.com/en/5.0/releases/5.0/)
- [Django 4.2 Release Notes](https://docs.djangoproject.com/en/4.2/releases/4.2/)
- [Django 4.0 Release Notes](https://docs.djangoproject.com/en/4.0/releases/4.0/)
- [Django Upgrade Guide](https://docs.djangoproject.com/en/5.1/howto/upgrade-version/)

## Authentication System

The application now includes a complete authentication system with:

- **User Registration** (`/account/signup`)
- **User Login** (`/account/login`)
- **User Logout** (`/account/logout`)
- **Profile Management** (`/account/profile`)
- **Password Reset** (`/account/password_reset/`)
- **Password Reset Confirmation** (`/account/reset/<uidb64>/<token>/`)

The authentication system includes:
- Custom registration form with username, first name, last name, and email
- Secure password reset via email
- Profile editing functionality
- Proper login/logout handling
- Redirect management with 'next' parameter support

## Authorization System

The application now enforces authorization on ALL pages with the following features:

- **Middleware-based Protection**: All pages require authentication by default
- **Exempt URLs**: Login, signup, password reset, admin, static and media files are accessible without authentication
- **Automatic Redirects**: Unauthenticated users are redirected to login page
- **Preserved Redirects**: After login, users are redirected to their originally requested page
- **Secure Access**: Only logged-in users can access the application functionality

## Docker Quick Reference

### First Time Setup
```bash
# Build the images
docker-compose build

# Start services
docker-compose up -d

# Check logs
docker-compose logs -f
```

### Common Commands
```bash
# Run migrations
docker-compose exec web python manage.py migrate

# Create superuser
docker-compose exec web python manage.py createsuperuser

# Collect static files
docker-compose exec web python manage.py collectstatic

# Run Django shell
docker-compose exec web python manage.py shell

# View logs
docker-compose logs -f web
docker-compose logs -f db

# Restart services
docker-compose restart web

# Stop all services
docker-compose down

# Stop and remove volumes (WARNING: deletes database)
docker-compose down -v
```

### Troubleshooting
```bash
# Rebuild after changing requirements.txt
docker-compose up -d --build

# Access container shell
docker-compose exec web sh

# Check database connection
docker-compose exec db psql -U roadlink -d roadlink
```

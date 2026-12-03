import os
from urllib.parse import urlparse, quote_plus
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "auth-local-only-change-me")
DEBUG = False
ALLOWED_HOSTS = ["*"]
ROOT_URLCONF = "auth_service.urls"
WSGI_APPLICATION = "auth_service.wsgi.application"
INSTALLED_APPS = ["django.contrib.contenttypes", "django.contrib.auth", "api"]
MIDDLEWARE = ["api.middleware.RequestIDMiddleware"]
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
_database_url = os.getenv("DATABASE_URL")
if not _database_url:
    _db_user = quote_plus(os.getenv("DB_USER", "authuser"))
    _db_password = quote_plus(os.getenv("DB_PASSWORD", "authpass_dev"))
    _database_url = f"postgres://{_db_user}:{_db_password}@{os.getenv('DB_HOST', 'localhost')}:{os.getenv('DB_PORT', '5432')}/{os.getenv('DB_NAME', 'authdb')}"
_db = urlparse(_database_url)
DATABASES = {"default": {"ENGINE": "django.db.backends.postgresql", "NAME": _db.path.lstrip("/"), "USER": _db.username or "", "PASSWORD": _db.password or "", "HOST": _db.hostname or "localhost", "PORT": _db.port or 5432, "CONN_MAX_AGE": 60, "OPTIONS": {"connect_timeout": 3}}}

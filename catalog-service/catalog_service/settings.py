import os
from urllib.parse import urlparse, quote_plus
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "catalog-local-only-change-me")
DEBUG = False
ALLOWED_HOSTS = ["*"]
ROOT_URLCONF = "catalog_service.urls"
WSGI_APPLICATION = "catalog_service.wsgi.application"
INSTALLED_APPS = ["django.contrib.contenttypes", "django.contrib.auth", "catalog"]
MIDDLEWARE = ["catalog.middleware.RequestIDMiddleware", "catalog.middleware.JWTAuthMiddleware"]
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
_database_url = os.getenv("DATABASE_URL")
if not _database_url:
    _db_user = quote_plus(os.getenv("DB_USER", "cataloguser"))
    _db_password = quote_plus(os.getenv("DB_PASSWORD", "catalogpass_dev"))
    _database_url = f"postgres://{_db_user}:{_db_password}@{os.getenv('DB_HOST', 'localhost')}:{os.getenv('DB_PORT', '5432')}/{os.getenv('DB_NAME', 'catalogdb')}"
_db = urlparse(_database_url)
DATABASES = {"default": {"ENGINE": "django.db.backends.postgresql", "NAME": _db.path.lstrip("/"), "USER": _db.username or "", "PASSWORD": _db.password or "", "HOST": _db.hostname or "localhost", "PORT": _db.port or 5432, "CONN_MAX_AGE": 60, "OPTIONS": {"connect_timeout": 3}}}

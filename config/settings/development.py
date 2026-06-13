"""
Development settings — DEBUG=True, local PostgreSQL, relaxed security.
"""
from .base import *  # noqa: F403, F401

DEBUG = True

ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "localhost,127.0.0.1").split(",")  # noqa: F405

CORS_ALLOW_ALL_ORIGINS = True
CORS_ALLOWED_ORIGINS = os.getenv(  # noqa: F405
    "CORS_ORIGINS", "http://localhost:8000,http://127.0.0.1:8000"
).split(",")

# Add browsable API in dev
REST_FRAMEWORK["DEFAULT_RENDERER_CLASSES"] = (  # noqa: F405
    "rest_framework.renderers.JSONRenderer",
    "rest_framework.renderers.BrowsableAPIRenderer",
)

# Email backend for dev (console)
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# Disable security settings that interfere with local dev
SECURE_SSL_REDIRECT = False
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False

"""
Staging settings — production-like but with DEBUG for testing.
"""
from .base import *  # noqa: F403, F401
from .production import *  # noqa: F403, F401

DEBUG = True

# Override production security for staging
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

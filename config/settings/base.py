"""
Base Django 5.2.5 settings for VetAI — Pet Health Chatbot.
Shared across all environments (development, staging, production).
"""
import os
from pathlib import Path
from datetime import timedelta

BASE_DIR = Path(__file__).resolve().parent.parent.parent

# ── Core Django settings ─────────────────────────────────────────────────

SECRET_KEY = os.getenv("SECRET_KEY", "django-insecure-change-me-in-production-REPLACE-THIS")

DEBUG = False  # Overridden in environment-specific settings

ALLOWED_HOSTS: list[str] = []

# ── Application definition ───────────────────────────────────────────────

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    # Third-party
    "rest_framework",
    "rest_framework_simplejwt",
    "corsheaders",
    # Local apps
    "core",
    "users",
    "chat",
]

MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

# ── Database — PostgreSQL only ───────────────────────────────────────────

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@localhost:5432/vetai_django",
)


def _parse_db_url(url: str) -> dict:
    """Parse a database URL into Django DATABASES config."""
    import re
    match = re.match(
        r"postgres(?:ql)?://(?P<USER>[^:]+):(?P<PASSWORD>[^@]+)@"
        r"(?P<HOST>[^:/]+)(?::(?P<PORT>\d+))?/(?P<NAME>.+)",
        url,
    )
    if not match:
        raise ValueError(f"Invalid DATABASE_URL: {url}")
    return {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": match.group("NAME"),
        "USER": match.group("USER"),
        "PASSWORD": match.group("PASSWORD"),
        "HOST": match.group("HOST"),
        "PORT": match.group("PORT") or "5432",
        "OPTIONS": {
            "options": "-c search_path=public",
        },
    }


DATABASES = {"default": _parse_db_url(DATABASE_URL)}

# ── Password validation ──────────────────────────────────────────────────

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# ── Internationalization ─────────────────────────────────────────────────

LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

# ── Static & Media files ─────────────────────────────────────────────────

STATIC_URL = "static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"

MEDIA_URL = "media/"
MEDIA_ROOT = BASE_DIR / "media"

UPLOAD_DIR = BASE_DIR / "uploads"
MAX_IMAGE_SIZE_MB = int(os.getenv("MAX_IMAGE_SIZE_MB", "10"))

# ── Default primary key field ────────────────────────────────────────────

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ── Custom User model ────────────────────────────────────────────────────

AUTH_USER_MODEL = "users.User"

# ── Django REST Framework ────────────────────────────────────────────────

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    ),
    "DEFAULT_PERMISSION_CLASSES": (
        "rest_framework.permissions.IsAuthenticated",
    ),
    "DEFAULT_RENDERER_CLASSES": (
        "rest_framework.renderers.JSONRenderer",
    ),
    "DEFAULT_PARSER_CLASSES": (
        "rest_framework.parsers.JSONParser",
        "rest_framework.parsers.MultiPartParser",
        "rest_framework.parsers.FormParser",
    ),
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 50,
}

# ── Simple JWT — Bearer token authentication ─────────────────────────────

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(hours=1),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
    "ROTATE_REFRESH_TOKENS": True,
    "BLACKLIST_AFTER_ROTATION": True,
    "AUTH_HEADER_TYPES": ("Bearer",),
    "AUTH_TOKEN_CLASSES": ("rest_framework_simplejwt.tokens.AccessToken",),
}

# ── CORS ─────────────────────────────────────────────────────────────────

CORS_ALLOW_CREDENTIALS = True

# ── Groq API ─────────────────────────────────────────────────────────────

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")

# ── Image Model ──────────────────────────────────────────────────────────

IMAGE_MODEL_NAME = os.getenv("IMAGE_MODEL_NAME", "google/vit-base-patch16-224-in21k")
IMAGE_MODEL_PATH = os.getenv(
    "IMAGE_MODEL_PATH",
    str(BASE_DIR / "data" / "model_checkpoints" / "vit-pet-disease.pth"),
)
DEVICE = os.getenv("DEVICE", "cpu")

# ── LLM Settings ─────────────────────────────────────────────────────────

LLM_TEMPERATURE = float(os.getenv("LLM_TEMPERATURE", "0.4"))
LLM_MAX_TOKENS = int(os.getenv("LLM_MAX_TOKENS", "1024"))

# ── Login / Logout redirects ─────────────────────────────────────────────

LOGIN_URL = "/login/"
LOGIN_REDIRECT_URL = "/"
LOGOUT_REDIRECT_URL = "/login/"

# ── Static files (Whitenoise) ────────────────────────────────────────────

STATICFILES_STORAGE = "whitenoise.storage.CompressedManifestStaticFilesStorage"

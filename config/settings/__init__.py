"""
Environment-based settings loader.
Set DJANGO_ENV to 'development', 'staging', or 'production'.
Defaults to 'development'.
"""
import os
from dotenv import load_dotenv

load_dotenv()

ENV = os.getenv("DJANGO_ENV", "development").lower()

if ENV == "production":
    from .production import *  # noqa: F403, F401
elif ENV == "staging":
    from .staging import *  # noqa: F403, F401
else:
    from .development import *  # noqa: F403, F401

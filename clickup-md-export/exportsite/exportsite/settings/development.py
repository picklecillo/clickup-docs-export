import sys

from .base import *  # noqa: F403
from .base import (
    INSTALLED_APPS,
    TEMPLATES,
)
from .base import (
    MIDDLEWARE as BASE_MIDDLEWARE,
)

SECRET_KEY = "django-insecure-ri5q9--d-dfjhfbvhhd--r610hy_&0!2b+(=(tn@w1s$#_n48("  # noqa: S105

TESTING = "test" in sys.argv
DEBUG = True

if not TESTING:
    INSTALLED_APPS += [
        "django_browser_reload",
        "debug_toolbar",
    ]

    MIDDLEWARE = [
        "django_browser_reload.middleware.BrowserReloadMiddleware",
        "debug_toolbar.middleware.DebugToolbarMiddleware",
        *BASE_MIDDLEWARE,
    ]

INTERNAL_IPS = [
    "127.0.0.1",
]

EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

TEMPLATES[0]["OPTIONS"]["debug"] = DEBUG

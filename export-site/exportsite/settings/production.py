from .base import *  # noqa: F403
from .base import env_config

# See https://docs.djangoproject.com/en/5.1/howto/deployment/checklist/

DEBUG = False
TESTING = False
LOGGING = True

ALLOWED_HOSTS = ["127.0.0.1", "picklecillo.pythonanywhere.com"]

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = env_config.get("SECRET_KEY", "im-a-secret")

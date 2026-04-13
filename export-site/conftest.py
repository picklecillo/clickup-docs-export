import django
from django.conf import settings


def pytest_configure(config):
    if not settings.configured:
        django.setup()


def pytest_sessionstart(session):
    if 'testserver' not in settings.ALLOWED_HOSTS:
        settings.ALLOWED_HOSTS.append('testserver')

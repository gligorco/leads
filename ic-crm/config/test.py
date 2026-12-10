from .settings import *  # noqa: F401,F403
DEBUG = False
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}}
STATICFILES_STORAGE = "django.contrib.staticfiles.storage.StaticFilesStorage"

import os
from .base import *

SECRET_KEY = SECRET_KEY or os.getenv('DJANGO_SECRET_KEY') or 'django-insecure-local-dev-only'

DEBUG = True

ALLOWED_HOSTS = ['*']

CORS_ALLOW_ALL_ORIGINS = True

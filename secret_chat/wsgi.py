"""
WSGI config for secret_chat project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'secret_chat.settings')

application = get_wsgi_application()


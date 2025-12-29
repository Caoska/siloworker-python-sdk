#!/usr/bin/env python3
"""Django webhook server example for SiloWorker."""

from django.conf import settings
from django.http import JsonResponse
from django.urls import path
from django.core.wsgi import get_wsgi_application
import os

from siloworker.webhooks import WebhookUtils

# Configure Django settings
if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY='your-secret-key-here',
        ROOT_URLCONF=__name__,
        ALLOWED_HOSTS=['*'],
    )

# Webhook handler
def handle_webhook_event(event):
    """Handle incoming webhook events."""
    print(f"📨 Received {event.type} event")
    print(f"   Data: {event.data}")

# Create webhook handler
webhook_handler = WebhookUtils.create_django_handler(
    secret="your-webhook-secret",
    on_event=handle_webhook_event
)

# URL patterns
urlpatterns = [
    path('webhook/', webhook_handler, name='webhook'),
]

# WSGI application
application = get_wsgi_application()

if __name__ == '__main__':
    print("🚀 Starting Django webhook server...")
    print("📡 Webhook endpoint: http://localhost:8000/webhook/")
    
    # Run development server
    from django.core.management import execute_from_command_line
    import sys
    
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', __name__)
    execute_from_command_line([sys.argv[0], 'runserver', '8000'])

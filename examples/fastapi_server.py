#!/usr/bin/env python3
"""FastAPI webhook server example for SiloWorker."""

from fastapi import FastAPI, Request
import uvicorn

from siloworker.webhooks import WebhookUtils

app = FastAPI(title="SiloWorker Webhook Server")

def handle_webhook_event(event):
    """Handle incoming webhook events."""
    print(f"📨 Received {event.type} event")
    print(f"   Data: {event.data}")

# Create webhook handler
webhook_handler = WebhookUtils.create_fastapi_handler(
    secret="your-webhook-secret",
    on_event=handle_webhook_event
)

@app.post("/webhook")
async def webhook_endpoint(request: Request):
    """Webhook endpoint for SiloWorker events."""
    return await webhook_handler(request)

@app.get("/")
async def root():
    """Health check endpoint."""
    return {"message": "SiloWorker webhook server is running"}

if __name__ == "__main__":
    print("🚀 Starting FastAPI webhook server...")
    print("📡 Webhook endpoint: http://localhost:8000/webhook")
    print("🔍 Health check: http://localhost:8000/")
    
    uvicorn.run(app, host="0.0.0.0", port=8000)

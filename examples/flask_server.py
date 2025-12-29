"""Advanced usage example with Flask webhook handling."""

from flask import Flask, request
from siloworker import SiloWorker, WorkflowNode, WorkflowConnection, WebhookUtils

app = Flask(__name__)
client = SiloWorker("your-api-key")

# Webhook handling
def handle_webhook_event(event):
    """Handle incoming webhook events."""
    print(f"🔔 Webhook received: {event.type}")
    
    if event.type == "run.completed":
        print(f"✅ Run completed: {event.data['run_id']}")
        # Send notification, update database, etc.
    elif event.type == "run.failed":
        print(f"❌ Run failed: {event.data['run_id']}")
        # Alert team, retry logic, etc.
    elif event.type == "step.completed":
        print(f"📝 Step completed: {event.data.get('step', {}).get('node_id')}")

# Create webhook handler
webhook_handler = WebhookUtils.create_flask_handler(
    secret="your-webhook-secret",
    on_event=handle_webhook_event
)

app.route("/webhooks/siloworker", methods=["POST"])(webhook_handler)

@app.route("/api/trigger-workflow", methods=["POST"])
def trigger_workflow():
    """Trigger a workflow via API."""
    try:
        data = request.json
        agent_id = data["agent_id"]
        input_data = data["input"]
        
        result = client.start_run(
            agent_id=agent_id,
            input_data=input_data,
            webhook=f"{request.host_url}webhooks/siloworker"
        )
        
        return result
    except Exception as e:
        return {"error": str(e)}, 500

@app.route("/api/runs/<run_id>", methods=["GET"])
def get_run(run_id):
    """Get run status."""
    try:
        run = client.get_run(run_id)
        return run
    except Exception as e:
        return {"error": str(e)}, 500

@app.route("/api/runs/<run_id>/resume", methods=["POST"])
def resume_run(run_id):
    """Resume a failed run."""
    try:
        data = request.json or {}
        from_step = data.get("from_step")
        result = client.resume_run(run_id, from_step)
        return result
    except Exception as e:
        return {"error": str(e)}, 500

@app.route("/api/batch/resume-failed", methods=["POST"])
def batch_resume_failed():
    """Resume all failed runs."""
    try:
        data = request.json or {}
        agent_id = data.get("agent_id")
        result = client.bulk_resume_failed(agent_id)
        return result
    except Exception as e:
        return {"error": str(e)}, 500

if __name__ == "__main__":
    print("🚀 Starting Flask server with SiloWorker integration...")
    app.run(debug=True, port=3000)

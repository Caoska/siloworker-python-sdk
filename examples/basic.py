"""Basic usage example for SiloWorker Python SDK."""

import asyncio
from siloworker import SiloWorker, WorkflowNode, WorkflowConnection


async def main():
    # Initialize client
    client = SiloWorker("your-api-key")
    
    try:
        # Create a simple workflow
        projects = client.list_projects()
        project_id = projects[0]["project_id"]
        
        # Define workflow nodes
        email_node = WorkflowNode(
            id="email_step",
            type="sendgrid",
            config={
                "to": "{{input.email}}",
                "subject": "Welcome!",
                "text": "Thanks for signing up, {{input.name}}!"
            }
        )
        
        result = client.create_agent(
            project_id=project_id,
            name="Welcome Email Workflow",
            nodes=[email_node],
            connections=[]
        )
        
        agent_id = result["agent_id"]
        print(f"✅ Created agent: {agent_id}")
        
        # Execute the workflow
        run_result = client.execute_workflow(
            agent_id=agent_id,
            input_data={
                "email": "user@example.com",
                "name": "John Doe"
            },
            wait=True
        )
        
        print(f"✅ Workflow completed: {run_result['status']}")
        print("📧 Email sent successfully!")
        
    except Exception as error:
        print(f"❌ Error: {error}")


if __name__ == "__main__":
    asyncio.run(main())

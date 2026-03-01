"""Main Application."""

import os
from dotenv import load_dotenv
from fastapi import FastAPI
import uvicorn

from ag_ui_adk import ADKAgent, add_adk_fastapi_endpoint
from agents.supervisor_agent import supervisor_agent

load_dotenv()

# Create ADK middleware agent instance
# This is the single entry point exposed to the UI.
# It uses the Supervisor Agent as its core logic.
adk_supervisor_agent = ADKAgent(
    adk_agent=supervisor_agent,
    app_name="agents",
    user_id="demo_user",
    session_timeout_seconds=3600,
    use_in_memory_services=True,
)

# Create FastAPI app
app = FastAPI(title="Multi-Agent Orchestrator API")

# Add the ADK endpoint for CopilotKit interaction
add_adk_fastapi_endpoint(app, adk_supervisor_agent, path="/")


if __name__ == "__main__":
    if not os.getenv("GOOGLE_API_KEY"):
        print("⚠️  Warning: GOOGLE_API_KEY environment variable not set!")
        print("   Set it with: export GOOGLE_API_KEY='your-key-here'")
        print("   Get a key from: https://aistudio.google.com/app/apikey")
        print()

    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)

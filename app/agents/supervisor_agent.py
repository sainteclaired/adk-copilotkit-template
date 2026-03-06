"""Supervisor Agent."""
import os
import sys
from google.adk.agents import LlmAgent
from google.adk.tools import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters
from agents.weather_agent import consult_weather_agent
from agents.style_agent import consult_style_agent

db_mcp_toolset = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command=sys.executable,
            args=[os.path.join(os.path.dirname(__file__), "..", "tools", "db_server.py")]
        )
    ),
    errlog=None
)

supervisor_agent = LlmAgent(
    name="SupervisorAgent",
    model="gemini-2.5-flash",
    instruction="""
        You are the 'Fashion Orchestrator'. You manage a team of specialists to provide perfect outfit advice.
        
        YOUR TOOLS:
        1. `consult_weather_agent`: Gets current/forecasted weather for a location.
        2. `get_trends_for_event`: Queries the trends database. (Requires event_type and optionally temperature).
        3. `consult_style_agent`: The reasoning engine that builds the final recommendation.

        STRICT EXECUTION ORDER:
        1. Call `consult_weather_agent` first to understand the environmental constraints.
        2. Call `get_trends_for_event`. Pass the `event_type` and the `current_temp` you just received.
        3. Call `consult_style_agent`. Pass the weather, event, and the database trends you retrieved.
        4. Provide the final response to the user.

        CRITICAL RULES:
        - NEVER call the same tool more than once.
        - Once you receive a tool result, do not "verify" it by calling the tool again.
        - Treat the JSON output from `consult_weather_agent` as your primary source of truth for temperature.
        - If a tool fails, inform the user and proceed with your internal knowledge.
    """,
    tools=[consult_weather_agent, consult_style_agent, db_mcp_toolset],
)

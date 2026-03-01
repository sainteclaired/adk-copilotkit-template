"""Weather Agent."""
import json
import os
from google import genai
from tools.weather_api import fetch_weather
from google.adk.tools import ToolContext

async def consult_weather_agent(tool_context: ToolContext, location: str, time: str) -> str:
    """
    Ask the weather specialist agent for a forecast.
    
    Args:
        location: The location to get the weather for (e.g., "Seattle, WA").
        time: The time of the forecast (e.g., "this evening", "tomorrow morning").
    """
    # 1. Fetch raw data from the weather API
    raw_weather = await fetch_weather(location, time)
    
    if raw_weather.get("status") == "error":
         error_msg = f"Failed to get weather: {raw_weather.get('message')}"
         return json.dumps({"summary": error_msg, "location": location, "error": True})
    
    # 2. Use a smaller/fast model to interpret the raw data as the "Weather Agent"
    client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
    
    prompt = f"""
    You are a helpful Weather Assistant. 
    A user needs the weather forecast for {location} at the following time: {time}.
    
    Here is the raw data from the weather API:
    {json.dumps(raw_weather, indent=2)}
    
    Analyze the raw data and provide a concise, readable forecast answering the user's needs.
    """
    
    try:
        # Use aio to make it non-blocking
        response = await client.aio.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )
        # We explicitly wrap the response so it is easy to parse on the frontend,
        # but the LLM supervisor receives this raw string.
        result_payload = {
            "summary": response.text,
            "current_temp": raw_weather.get("current_temperature_celsius", "N/A"),
            "precipitation": raw_weather.get("precipitation_mm", "N/A"),
            "daily_high": raw_weather.get("daily_high_celsius", "N/A"),
            "daily_low": raw_weather.get("daily_low_celsius", "N/A"),
            "location": location
        }
        # EXPERIMENT: Save the result into the agent's shared state
        tool_context.state["latest_weather"] = result_payload
        return json.dumps(result_payload)
    except Exception as e:
         return json.dumps({"summary": f"Weather agent failed to analyze data: {str(e)}", "location": location})

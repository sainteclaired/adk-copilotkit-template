"""Style Agent."""
import os
from google import genai
from google.adk.tools import ToolContext

async def consult_style_agent(tool_context: ToolContext, event: str, weather_condition: str) -> str:
    """
    Ask the styling specialist agent for an outfit recommendation based on the event and weather.
    
    Args:
        event: The type of event (e.g., "outdoor wedding", "casual brunch").
        weather_condition: The current or forecasted weather condition (e.g., "15°C and raining heavily").
    """
    
    client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
    
    prompt = f"""
    You are a professional Fashion Stylist. 
    A user needs outfit recommendations for the following event: "{event}".
    
    The weather forecast for the event is: "{weather_condition}".
    
    Provide a practical, stylish, and comfortable outfit recommendation that accounts for both the event's formality and the weather. 
    Explain why you chose the pieces you are recommending.
    """
    
    try:
        response = await client.aio.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )
        return response.text
    except Exception as e:
         return f"Style agent failed to give recommendation: {str(e)}"

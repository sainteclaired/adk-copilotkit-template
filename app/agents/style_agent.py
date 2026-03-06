"""Style Agent."""
import os
from google import genai
from google.adk.tools import ToolContext

async def consult_style_agent(tool_context: ToolContext, event: str, weather_condition: str, trendy_styles: str = "") -> str:
    """
    Ask the styling specialist agent for an outfit recommendation based on the event, weather, and current trends.
    
    Args:
        event: The type of event (e.g., "outdoor wedding", "casual brunch").
        weather_condition: The current or forecasted weather condition (e.g., "15°C and raining heavily").
        trendy_styles: Optional information about current fashion trends retrieved from the database.
    """
    
    client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
    
    prompt = f"""
    You are a professional Fashion Stylist specialized in 'Weather-Adaptive Fashion'. 
    
    USER TASK: Provide outfit recommendations for: "{event}".
    WEATHER CONSTRAINTS: "{weather_condition}".
    POTENTIAL TRENDS FROM DATABASE: 
    {trendy_styles if trendy_styles else "No specific database trends found. Use classic seasonal staples."}

    STEP 1: WEATHER CRITIQUE
    - Analyze the temperature and precipitation. 
    - Identify 'Danger Zones' (e.g., "It's too cold for silk," "Rain will ruin suede," "Wind makes wide-brim hats impractical").

    STEP 2: TREND FILTERING
    - Review the 'POTENTIAL TRENDS' provided above.
    - DISCARD any trends that are physically incompatible with the WEATHER CONSTRAINTS.
    - SELECT the top 2-3 trends that can be safely adapted for this weather.

    STEP 3: OUTFIT CONSTRUCTION
    - Build a complete outfit (Base layer, Outerwear, Footwear, Accessories).
    - Ensure the outfit is FORMAL enough for a "{event}" but PRACTICAL for "{weather_condition}".
    - If it is raining, prioritize waterproof or 'high-clearance' footwear.
    - If it is cold (< 15°C), ensure layering is the focus.

    FINAL OUTPUT:
    Provide a friendly, professional recommendation. Explain exactly which trends you kept and why you discarded others based on the weather.
    """
    
    try:
        response = await client.aio.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )
        return response.text
    except Exception as e:
         return f"Style agent failed to give recommendation: {str(e)}"

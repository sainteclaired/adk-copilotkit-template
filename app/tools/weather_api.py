"""Weather API tool using Open-Meteo."""
import httpx
import asyncio
from typing import Dict, Any

async def fetch_weather(location: str, date: str) -> Dict[str, Any]:
    """
    Fetches the weather forecast for a given location and date using Open-Meteo API.
    """
    try:
        # 1. Geocode the location
        # Sanitize: Open-Meteo geocoding works best with just city names, 
        # commas (like "San Diego, CA") often cause zero results.
        search_name = location.split(',')[0].strip()
        
        geocode_url = "https://geocoding-api.open-meteo.com/v1/search"
        async with httpx.AsyncClient() as client:
            geo_response = await client.get(
                geocode_url, 
                params={"name": search_name, "count": 1, "language": "en", "format": "json"}
            )
            geo_response.raise_for_status()
            geo_data = geo_response.json()
            
            if not geo_data.get("results"):
                return {"status": "error", "message": f"Could not find coordinates for location: {location}"}
                
            result = geo_data["results"][0]
            lat = result["latitude"]
            lon = result["longitude"]
            
            # 2. Fetch the weather
            weather_url = "https://api.open-meteo.com/v1/forecast"
            weather_response = await client.get(
                weather_url,
                params={
                    "latitude": lat,
                    "longitude": lon,
                    "current": "temperature_2m,relative_humidity_2m,apparent_temperature,is_day,precipitation,rain,showers,snowfall,weather_code,cloud_cover,pressure_msl,surface_pressure,wind_speed_10m,wind_direction_10m,wind_gusts_10m",
                    "hourly": "temperature_2m",
                    "daily": "weather_code,temperature_2m_max,temperature_2m_min,sunrise,sunset,precipitation_sum",
                    "timezone": "auto"
                }
            )
            weather_response.raise_for_status()
            weather_data = weather_response.json()
            
            # 3. Format the output
            current = weather_data.get("current", {})
            daily = weather_data.get("daily", {})
            
            temp = current.get("temperature_2m", "N/A")
            precipitation = current.get("precipitation", "N/A")
            max_temp = daily.get("temperature_2m_max", ["N/A"])[0] if daily.get("temperature_2m_max") else "N/A"
            min_temp = daily.get("temperature_2m_min", ["N/A"])[0] if daily.get("temperature_2m_min") else "N/A"
            
            summary = (
                f"Current weather in {location}: {temp}°C, Precipitation: {precipitation}mm. "
                f"Today's high: {max_temp}°C, low: {min_temp}°C."
            )
            
            return {
                "status": "success",
                "location": location,
                "current_temperature_celsius": temp,
                "precipitation_mm": precipitation,
                "daily_high_celsius": max_temp,
                "daily_low_celsius": min_temp,
                "summary": summary,
                "raw_data": weather_data
            }
            
    except Exception as e:
        return {"status": "error", "message": f"Error fetching weather: {str(e)}"}

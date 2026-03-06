"""SurrealDB MCP server using FastMCP."""
import os
import json
import sys
from fastmcp import FastMCP
from dotenv import load_dotenv
from surreal_helper import SurrealClient

# Load environment variables
load_dotenv()

# Create FastMCP server
mcp = FastMCP("FashionDatabase")

@mcp.tool()
async def get_trends_for_event(event_type: str, temperature_celsius: float = None) -> str:
    """
    Retrieves the latest fashion trends from the database for a specific event type and weather.
    
    Args:
        event_type: The category of event (e.g., 'wedding', 'cocktail party').
        temperature_celsius: Optional current temperature to filter trends by season.
    """
    # Infer season from temperature if provided
    season_filter = "All Season"
    if temperature_celsius is not None:
        if temperature_celsius < 10: season_filter = "Winter"
        elif temperature_celsius < 20: season_filter = "Autumn"
        elif temperature_celsius < 25: season_filter = "Spring"
        else: season_filter = "Summer"

    # Extract config
    db_url = os.getenv("SURREAL_URL", "")
    db_user = os.getenv("SURREAL_USER", "")
    db_pass = os.getenv("SURREAL_PASS", "")
    db_ns = os.getenv("SURREAL_NS", "test")
    db_name = os.getenv("SURREAL_DB", "test")

    client = SurrealClient(db_url, db_user, db_pass, db_ns, db_name)
    event_query = event_type.lower()
    
    # --- MOCK MODE ---
    if client.is_mock_mode():
        try:
            seed_path = os.path.join(os.path.dirname(__file__), "..", "seed-data", "fashion_trends.json")
            with open(seed_path, "r") as f:
                trends_data = json.load(f)
            
            results = [
                item for item in trends_data 
                if (event_query in item["event_type"].lower() or item["event_type"] == "any")
                and (item["season"] == season_filter or item["season"] == "All Season")
            ]
            return json.dumps(results[:5], indent=2)
        except Exception as e:
            return json.dumps([{"trend_name": "Classic Elegance", "description": "Always a safe bet."}])

    # --- REMOTE MODE ---
    try:
        print(f"--- MCP REMOTE MODE: Querying trends for {event_query} in {season_filter} ---", file=sys.stderr)
        with client.authenticated_connection() as sdb:
            # Polymorphic query handling both specific events and seasons
            query = """
                SELECT * FROM trends 
                WHERE (event_type = $event OR event_type = "any" OR event_type CONTAINS $event)
                AND (season = $season OR season = "All Season")
            """
            raw_response = sdb.query(query, {"event": event_query, "season": season_filter})
            
            # Unpack results safely
            records = []
            if isinstance(raw_response, list) and len(raw_response) > 0:
                first_res = raw_response[0]
                records = first_res.get('result', []) if isinstance(first_res, dict) else raw_response

            def surreal_serializer(obj):
                from surrealdb import RecordID
                return str(obj) if isinstance(obj, RecordID) else str(obj)

            return json.dumps(records[:10], indent=2, default=surreal_serializer)
            
    except Exception as e:
        import traceback
        traceback.print_exc(file=sys.stderr)
        return json.dumps({"status": "error", "message": str(e)})

if __name__ == "__main__":
    mcp.run()

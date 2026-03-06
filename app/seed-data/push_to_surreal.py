"""Push fashion trends seed data to SurrealDB."""
import json
import os
import sys
from dotenv import load_dotenv

# Add parent dir to path so we can import our tools
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from tools.surreal_helper import SurrealClient

# Load environment variables
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"))

def push_data():
    """Seeds the SurrealDB database with synthetic fashion trend data."""
    
    # Extract config from environment
    db_url = os.getenv("SURREAL_URL", "")
    db_user = os.getenv("SURREAL_USER", "")
    db_pass = os.getenv("SURREAL_PASS", "")
    db_ns = os.getenv("SURREAL_NS", "")
    db_name = os.getenv("SURREAL_DB", "")

    # Initialize client with explicit parameters
    client = SurrealClient(db_url, db_user, db_pass, db_ns, db_name)
    
    if not db_url:
        print("❌ Error: Missing SURREAL_URL in .env")
        sys.exit(1)

    # Load JSON data
    seed_file = os.path.join(os.path.dirname(__file__), "fashion_trends.json")
    try:
        with open(seed_file, "r") as f:
            trends = json.load(f)
    except Exception as e:
        print(f"❌ Error loading seed file: {e}")
        sys.exit(1)

    print(f"🚀 Connecting to: {db_url}")
    
    try:
        # Use the new combined context manager
        with client.authenticated_connection() as sdb:
            print(f"🔑 Authentication successful for user: {db_user}")

            print(f"🧹 Cleaning up existing 'trends' table...")
            sdb.query("DELETE trends")

            print(f"📤 Pushing {len(trends)} fashion trends...")
            results = sdb.insert("trends", trends)
            
            print(f"✅ Success! Inserted {len(results)} records.")

    except Exception as e:
        print(f"❌ Operation failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    push_data()

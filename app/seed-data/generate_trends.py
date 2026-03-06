import json
import random
import os

def generate():
    event_types = [
        "wedding", "cocktail party", "play", "symphony", "wedding rehearsal", 
        "gala", "business formal", "casual brunch", "art gallery opening", "date night"
    ]

    trends = [
        "Sustainable Fabrics", "Monochrome Tailoring", "Oversized Blazers", "Sheer Layering",
        "Bold Floral Prints", "Minimalist 90s Style", "Vintage-Inspired Accessories", "Statement Sleeves",
        "Metallic Textures", "Pastel Power Suits", "Utility Chic", "Athleisure Luxe",
        "Bohemian Rhapsody", "Preppy Prep", "Gothic Glamour", "Neon Accents",
        "Earth Tones", "Velvet Everything", "Sequin Drip", "Leather Accents"
    ]

    seasons = ["Spring", "Summer", "Autumn", "Winter", "All Season"]

    data = []
    for i in range(100):
        event = random.choice(event_types)
        trend = random.choice(trends)
        season = random.choice(seasons)
        
        # Add logic to make description match the season/event better
        data.append({
            "id": f"trend:{i}",
            "trend_name": trend,
            "description": f"Currently, {trend} is a top choice for {event}s during {season}. It's highly recommended for its {random.choice(['breathability', 'warmth', 'versatility', 'bold aesthetic'])}.",
            "event_type": event,
            "season": season,
            "vibe": random.choice(["Trendy", "Classic", "Avant-garde", "Sophisticated", "Playful"]),
            "last_updated": "2026-03-02"
        })

    os.makedirs("app/seed-data", exist_ok=True)
    with open("app/seed-data/fashion_trends.json", "w") as f:
        json.dump(data, f, indent=2)
    print(f"✅ Generated 100 fashion trends with seasonal metadata.")

if __name__ == "__main__":
    generate()

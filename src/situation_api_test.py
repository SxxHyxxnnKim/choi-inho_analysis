import os
import json
import requests

from pathlib import Path
from dotenv import load_dotenv


# Project path
BASE_DIR = Path(__file__).resolve().parents[1]

RAW_DIR = BASE_DIR / "data" / "raw" / "sportquanta"

RAW_DIR.mkdir(parents=True, exist_ok=True)


# Load environment variables
load_dotenv(BASE_DIR / ".env")

API_TOKEN = os.getenv("SPORTQUANTA_API_TOKEN")

if not API_TOKEN:
    raise ValueError("API Token not found.")


# API configuration
BASE_URL = "https://api.sportquanta.com/v1"

HEADERS = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Accept": "application/json"
}


# API connection test
response = requests.get(
    f"{BASE_URL}/leagues",
    headers=HEADERS,
    timeout=30
)

print("Status Code:", response.status_code)

response.raise_for_status()

data = response.json()


# Save raw JSON
file_path = RAW_DIR / "leagues.json"

with open(file_path, "w", encoding="utf-8") as f:
    json.dump(
        data,
        f,
        ensure_ascii=False,
        indent=2
    )


# Display response
print(json.dumps(
    data,
    ensure_ascii=False,
    indent=2
))

print(f"\nSaved: {file_path}")
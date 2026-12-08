import os
import json
import requests

from pathlib import Path
from dotenv import load_dotenv


# ==================================================
# Project Path Configuration
# ==================================================

BASE_DIR = Path(__file__).resolve().parents[1]

RAW_DIR = BASE_DIR / "data" / "raw" / "sportradar"

RAW_DIR.mkdir(parents=True, exist_ok=True)


# ==================================================
# Environment Variables
# ==================================================

load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("SPORTRADAR_API_TOKEN")

if not API_KEY:
    raise ValueError("API Token not found.")

# ==================================================
# API Configuration
# ==================================================
BASE_URL = "https://api.sportradar.com/baseball/trial/v2/en"

HEADERS = {
    "accept": "application/json",
    "x-api-key": API_KEY
}

# ==================================================
# Supported Leagues check
# ==================================================

response = requests.get(
    f"{BASE_URL}/competitions.json",
    headers=HEADERS,
    timeout = 30
)

print("status code:", response.status_code)

response.raise_for_status()

data = response.json()

# ==================================================
# Save raw data
# ==================================================

file_path = RAW_DIR / "competitions.json"

with open(file_path, "w") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    
print(f"Competitions data saved to {file_path}")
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

file_path = RAW_DIR / "competitions.json"

with open(file_path, "w") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    
print(f"Competitions data saved to {file_path}")

# ==================================================
# search kbo season list
# ==================================================
COMPETITON_ID = "sr:competition:2541"

response = requests.get(
    f"{BASE_URL}/competitions/{COMPETITON_ID}/seasons.json",
    headers=HEADERS,
    timeout=30
)

print("status code:", response.status_code)

response.raise_for_status()

data = response.json()

file_path = RAW_DIR / "kbo_seasons.json"

with open(file_path, "w") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"KBO seasons data saved to {file_path}")

# ==================================================
# search KBO player using KBO SEASON ID
# ==================================================
SEASON_IDS = {
    2024: "sr:season:115179",
    2025: "sr:season:128213",
    2026: "sr:season:138278"
}

TARGET_SEASON = 2026
SEASON_ID = SEASON_IDS[TARGET_SEASON]

response = requests.get(
    f"{BASE_URL}/seasons/{SEASON_ID}/players.json",
    headers=HEADERS,
    timeout=30
)

print("status code:", response.status_code)

response.raise_for_status()

data = response.json()

file_path = RAW_DIR / f"kbo_players_{TARGET_SEASON}.json"

with open(file_path, "w") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    
print(f"KBO players data for season {TARGET_SEASON} saved to {file_path}")\
    

# ==================================================
# 최인호 info search
# id: "sr:player:3155644"
# ==================================================

PLAYER_ID = "sr:player:3155644"

response = requests.get(
    f"{BASE_URL}/players/{PLAYER_ID}/profile.json",
    headers=HEADERS,
    timeout=30
)

print("status code:", response.status_code)

response.raise_for_status()

data = response.json()

file_path = RAW_DIR / f"inho_choi_{PLAYER_ID}.json"

with open(file_path, "w") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)


print(json.dumps(data, ensure_ascii=False, indent=2))
print(f"Player data for {PLAYER_ID} saved to {file_path}")

# 최인호 경기별 기록 조회
response = requests.get(
    f"{BASE_URL}/players/{PLAYER_ID}/summaries.json",
    headers=HEADERS,
    timeout=30
)

print("Status Code:", response.status_code)

response.raise_for_status()

data = response.json()

file_path = RAW_DIR / "choi_inho_summaries.json"

with open(file_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"\nSaved: {file_path}")


# ==================================================
# game timeline call
# ==================================================

file_path = RAW_DIR / "choi_inho_summaries.json"

with open(file_path, "r", encoding="utf-8") as f:
    summaries_data = json.load(f)

SPORT_EVENT_ID = summaries_data["summaries"][0]["sport_event"]["id"]

print(SPORT_EVENT_ID)

# Sport Event Timeline 조회
response = requests.get(
    f"{BASE_URL}/sport_events/{SPORT_EVENT_ID}/timeline.json",
    headers=HEADERS,
    timeout=30
)

print("Status Code:", response.status_code)
response.raise_for_status()
data = response.json()

# 원천 데이터 저장
file_path = RAW_DIR / "choi_inho_timeline_sample.json"

with open(file_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Response Keys:", list(data.keys()))
print("Timeline Events:", len(data.get("timeline", [])))
print(f"Saved: {file_path}")


# ==================================================
# pitcher info call
# ex 원태인 : 2562919 
# ==================================================
# 4. 상대 투수 ID
PITCHER_ID = "sr:player:2562919"

# 5. 상대 투수 프로필 조회
response = requests.get(
    f"{BASE_URL}/players/{PITCHER_ID}/profile.json",
    headers=HEADERS,
    timeout=30
)

print("Status Code:", response.status_code)
response.raise_for_status()

data = response.json()

# 6. 응답 확인
print(json.dumps(data, ensure_ascii=False, indent=2))

# 7. 원천 데이터 저장
file_path = RAW_DIR / "pitcher_profile_sample.json"

with open(file_path, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    
print(f"Saved: {file_path}")
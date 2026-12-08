import os
import json
import requests

from pathlib import Path
from dotenv import load_dotenv


# ==================================================
# 1. Project Path Configuration
# ==================================================

BASE_DIR = Path(__file__).resolve().parents[1]

RAW_DIR = BASE_DIR / "data" / "raw" / "sportquanta"

RAW_DIR.mkdir(parents=True, exist_ok=True)


# ==================================================
# 2. Environment Variables
# ==================================================

load_dotenv(BASE_DIR / ".env")

API_TOKEN = os.getenv("SPORTQUANTA_API_TOKEN")

if not API_TOKEN:
    raise ValueError("API Token not found.")


# ==================================================
# 3. API Configuration
# ==================================================

BASE_URL = "https://api.sportquanta.com/v1"

HEADERS = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Accept": "application/json"
}

LEAGUE_ID = "kbo"

TEAM_ID = "tea_fc59a44082f8406098f6f70002220705"


# ==================================================
# 4. Common API Request Function
# ==================================================

def fetch_data(
    endpoint,
    filename,
    params=None,
    force_refresh=False
):

    file_path = RAW_DIR / filename

    # Load existing data
    if file_path.exists() and not force_refresh:

        print(f"Loading cached data: {filename}")

        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    # Request API
    url = f"{BASE_URL}/{endpoint}"

    print(f"\nRequest URL: {url}")

    response = requests.get(
        url,
        headers=HEADERS,
        params=params,
        timeout=30
    )

    print("Status Code:", response.status_code)

    response.raise_for_status()

    data = response.json()

    # Save raw JSON
    with open(file_path, "w", encoding="utf-8") as f:

        json.dump(
            data,
            f,
            ensure_ascii=False,
            indent=2
        )

    print(f"Saved: {file_path}")

    return data


# ==================================================
# 5. League Information
# ==================================================

def get_leagues():

    return fetch_data(
        endpoint="leagues",
        filename="leagues.json"
    )


# ==================================================
# 6. KBO Team Information
# ==================================================

def get_teams():

    return fetch_data(
        endpoint=f"{LEAGUE_ID}/teams",
        filename="kbo_teams.json"
    )


# ==================================================
# 7. Hanwha Eagles Roster
# ==================================================

def get_roster():

    return fetch_data(
        endpoint=f"{LEAGUE_ID}/teams/{TEAM_ID}/roster",
        filename="hanwha_roster.json"
    )


# ==================================================
# 8. Main Execution
# ==================================================

if __name__ == "__main__":

    # League information
    # leagues = get_leagues()

    # KBO team information
    # teams = get_teams()

    # Hanwha Eagles roster
    roster = get_roster()

    print("\n" + "=" * 60)
    print("Hanwha Eagles Roster")
    print("=" * 60)

    print(
        json.dumps(
            roster,
            ensure_ascii=False,
            indent=2
        )
    )
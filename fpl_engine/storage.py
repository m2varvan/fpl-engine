# Functions to store and export the fpl data
import json
import os
import time
from pathlib import Path

SEASON = os.getenv("FPL_SEASON", "2025-26")
SEASON_DIR = Path(__file__).resolve().parent.parent / "Data" / SEASON
RAW_DIR = SEASON_DIR / "raw"
PROCESSED_DIR = SEASON_DIR / "processed"


def save_json(data, filename: str):
    if filename == "bootstrap":
        # A live API request cannot select a historical season.
        year = int(data["events"][0]["deadline_time"][:4])
        live_season = f"{year}-{str(year + 1)[-2:]}"
        if live_season != SEASON:
            raise ValueError(f"API season is {live_season}. Set FPL_SEASON={live_season} before downloading.")

    filepath = RAW_DIR / f"{filename}.json"
    filepath.parent.mkdir(parents=True, exist_ok=True)
    
    with open(filepath, "w") as outfile:
        json.dump(data, outfile, indent=2)

def load_bootstrap():
    with open(RAW_DIR / "bootstrap.json") as f:
        data = json.load(f)
        print(f"Loaded {len(data['elements'])} players")
        print(f"Loaded {len(data['teams'])} teams")
        return data   

def load_fixtures():
    with open(RAW_DIR / "fixtures.json") as f:
        data = json.load(f)
        print(f"Loaded {len(data)} fixtures")
        return data

def load_player_history(player_id: int):
    with open(RAW_DIR / "players" / f"{player_id}.json") as f:
        return json.load(f)

def save_all_player_histories(client, player_ids: list):
    """
    Loops over every player and saves their history. 
    Includes a delay to avoid hammering the API
    """
    players_dir = RAW_DIR / "players"
    players_dir.mkdir(parents=True, exist_ok=True)

    # i tracks iteration index and pid  tracked item itself within player_ids
    for i, pid in enumerate(player_ids):
        filepath = players_dir / f"{pid}.json"

        if filepath.exists():
            continue

        data = client.fetch_player_history(pid)
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2)

        time.sleep(0.5)

        if i % 50 == 0:
            print(f" {i}/{len(player_ids)} players fetched...")

    print("Done - all player histories saved")

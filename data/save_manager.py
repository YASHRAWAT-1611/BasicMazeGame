import json
import os

SAVE_FILE = "data/save_data.json"

DEFAULT_DATA = {
    "level_stars": {str(i): 0 for i in range(1, 17)},
    "best_times": {str(i): None for i in range(1, 17)}
}

def save_game(data):
    with open(SAVE_FILE, "w") as f:
        json.dump(data, f, indent=4)

def load_game():
    # If file does not exist → create it
    if not os.path.exists(SAVE_FILE):
        save_game(DEFAULT_DATA)
        return DEFAULT_DATA

    # If file exists → try to load
    try:
        with open(SAVE_FILE, "r") as f:
            data = json.load(f)

        # Validate structure
        if "level_stars" not in data:
            raise ValueError("Invalid save structure")

        return data

    # If file is empty or corrupted → reset
    except (json.JSONDecodeError, ValueError):
        save_game(DEFAULT_DATA)
        return DEFAULT_DATA

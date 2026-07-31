"""
history.py — Match History (JSON Save/Load)
============================================
Handles all file I/O for match history.

Responsibilities:
  - Load existing history.json when the game starts
  - Append one new record per completed round
  - Save the updated list back to the file
  - Display a brief summary of past sessions at startup
  - Gracefully handle missing or corrupt JSON files

JSON Record Format:
  {
    "date":          "2026-07-27 21:05:12",
    "player_move":   "rock",
    "computer_move": "paper",
    "winner":        "computer"
  }

Imports from our project: None (safe standalone module)
"""

import json
import os
from datetime import datetime


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

# Default path to the history file
HISTORY_FILE = os.path.join("data", "history.json")


# ---------------------------------------------------------------------------
# Core Functions
# ---------------------------------------------------------------------------

def load_history(filepath: str = HISTORY_FILE) -> list:
    """
    Load match history from the JSON file.

    If the file does not exist, returns an empty list (first-time run).
    If the file is corrupt or unreadable, also returns an empty list
    and prints a warning — the game will NOT crash.

    Args:
        filepath (str): Path to the history JSON file.

    Returns:
        list: A list of round record dicts, or [] if unavailable.
    """
    # File doesn't exist yet — perfectly normal on first run
    if not os.path.exists(filepath):
        return []

    # File is empty (0 bytes) — treat as empty history
    try:
        if os.path.getsize(filepath) == 0:
            return []
    except OSError:
        return []

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)

        # Ensure we got a list (not a corrupted dict or null)
        if isinstance(data, list):
            return data
        else:
            print("  [!] History file had unexpected format. Starting fresh.")
            return []

    except json.JSONDecodeError:
        # File exists but JSON is invalid (e.g., mid-write corruption)
        print("  [!] Could not read history.json (corrupt file). Starting fresh.")
        return []

    except OSError as e:
        # Permission errors, disk errors, etc.
        print(f"  [!] Could not open history file: {e}. Starting fresh.")
        return []


def save_round(
    player_move: str,
    computer_move: str,
    winner: str,
    history_data: list,
    filepath: str = HISTORY_FILE,
) -> list:
    """
    Create a new round record, append it to history_data, and save to disk.

    Args:
        player_move   (str):  Player's move ('rock', 'paper', 'scissors').
        computer_move (str):  Computer's move.
        winner        (str):  'player', 'computer', or 'draw'.
        history_data  (list): The current in-memory history list.
        filepath      (str):  Path to the JSON file.

    Returns:
        list: Updated history_data with the new record appended.
    """
    # Build the record for this round
    record = {
        "date":          datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "player_move":   player_move,
        "computer_move": computer_move,
        "winner":        winner,
    }

    # Add to in-memory list
    history_data.append(record)

    # Ensure the data/ directory exists (create it silently if missing)
    _ensure_data_dir(filepath)

    # Write the full updated list back to the file
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(history_data, f, indent=2, ensure_ascii=False)

    except OSError as e:
        # Don't crash the game just because saving failed
        print(f"  ⚠️  Could not save history: {e}")

    return history_data


def display_past_summary(history_data: list) -> None:
    """
    Print a brief summary of matches from previous sessions at startup.

    Shows total games played and a win/loss/draw breakdown.

    Args:
        history_data (list): Loaded history records.
    """
    if not history_data:
        print("  📂  No previous match history found. Starting fresh!")
        return

    total  = len(history_data)
    wins   = sum(1 for r in history_data if r.get("winner") == "player")
    losses = sum(1 for r in history_data if r.get("winner") == "computer")
    draws  = sum(1 for r in history_data if r.get("winner") == "draw")

    print(f"  📂  Loaded {total} previous game(s) from history.")
    print(f"       Your all-time record  →  "
          f"Wins: {wins}  |  Losses: {losses}  |  Draws: {draws}")


def get_recent_rounds(history_data: list, count: int = 5) -> list:
    """
    Return the most recent N rounds from history.

    Useful for a future 'recent games' display feature.

    Args:
        history_data (list): All match records.
        count        (int):  Number of most recent rounds to return.

    Returns:
        list: Last `count` records (or fewer if history is short).
    """
    return history_data[-count:]


# ---------------------------------------------------------------------------
# Private Helper
# ---------------------------------------------------------------------------

def _ensure_data_dir(filepath: str) -> None:
    """
    Create the parent directory of `filepath` if it doesn't exist.

    Args:
        filepath (str): Full path to the target file.
    """
    directory = os.path.dirname(filepath)
    if directory and not os.path.exists(directory):
        os.makedirs(directory, exist_ok=True)

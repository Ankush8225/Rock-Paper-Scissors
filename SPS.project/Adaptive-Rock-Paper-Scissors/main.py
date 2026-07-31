"""
main.py — Program Entry Point
==============================
This is the ONLY file the player runs:

    python main.py

Responsibilities:
  - Display the welcome banner
  - Load previous match history from JSON
  - Show past session summary
  - Hand control to game.start_game()
  - Handle KeyboardInterrupt (Ctrl+C) gracefully

Imports from our project:
  - game    (start_game)
  - history (load_history, display_past_summary)
  - utils   (display_banner)
"""

import sys
from game    import start_game
from history import load_history, display_past_summary
from utils   import display_banner


def main() -> None:
    """
    Application entry point.

    Called when the script is run directly.
    Sets up the game environment and launches the session.
    """
    # Ensure UTF-8 output encoding for Windows terminal compatibility (emojis support)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")

    # ── Welcome Screen ───────────────────────────────────────────────────────
    display_banner()

    # ── Load History ─────────────────────────────────────────────────────────
    # Reads data/history.json — returns [] if file is missing or corrupt
    history_data = load_history()

    # Show how many games have been played before this session
    display_past_summary(history_data)

    print()
    print("  🧠  The AI learns your patterns as you play.")
    print("  💡  Tip: Mix up your moves to keep it guessing!\n")

    # ── Start the Game ───────────────────────────────────────────────────────
    start_game(history_data)


# ---------------------------------------------------------------------------
# Guard — only run if this file is executed directly
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        # Player pressed Ctrl+C — exit gracefully instead of showing a traceback
        print("\n\n  👋  Game interrupted. See you next time!\n")

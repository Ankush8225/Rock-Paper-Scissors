"""
utils.py — Shared Helper Functions
====================================
Contains all reusable utilities:
  - Player input validation
  - Thinking delay with personality messages
  - Win / loss / draw reaction messages
  - Display helpers (banner, dividers, move display)

Used by: game.py, main.py
Imports from our project: None (safe base module)
"""

import random
import time


# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

# Valid moves the player can enter (lowercase for easy comparison)
VALID_MOVES = ["rock", "paper", "scissors"]

# Short aliases the player can also type
MOVE_ALIASES = {
    "r": "rock",
    "p": "paper",
    "s": "scissors",
}

# Emoji icons for each move (makes output more visual)
MOVE_ICONS = {
    "rock":     "🪨  Rock",
    "paper":    "📄  Paper",
    "scissors": "✂️  Scissors",
}


# ---------------------------------------------------------------------------
# Thinking Messages (shown while AI "thinks")
# ---------------------------------------------------------------------------

THINKING_MESSAGES = [
    "Hmm...",
    "Let me think...",
    "Interesting choice...",
    "I almost didn't expect that.",
    "One moment...",
    "Calculating...",
    "Nice move.",
    "You're good at this...",
    "Let me reconsider...",
    "I see what you're doing.",
]

# Pre-move messages (shown before AI reveals its pick)
PRE_MOVE_MESSAGES = [
    "Hmm... I have an idea.",
    "Let's see...",
    "I've made my decision.",
    "This time I'm sure.",
    "My gut says...",
    "I'll go with this.",
    "Here's my move!",
    "Feeling confident.",
]

# Result messages — keyed by outcome from the AI's perspective
RESULT_MESSAGES = {
    "player": [          # Player won (AI lost)
        "Nice move! Well played.",
        "I didn't see that coming.",
        "You got me this time.",
        "Impressive. You outplayed me.",
        "Alright, fair enough.",
    ],
    "computer": [        # AI won
        "I predicted that!",
        "Too easy. 😏",
        "I knew you'd do that.",
        "Called it.",
        "My pattern analysis was right.",
    ],
    "draw": [            # Draw
        "We thought the same.",
        "Great minds think alike!",
        "A tie? How boring... try again.",
        "Same wavelength!",
        "Draw! Let's go again.",
    ],
}


# ---------------------------------------------------------------------------
# Input Functions
# ---------------------------------------------------------------------------

def get_player_move() -> str:
    """
    Prompt the player to enter a move.

    Keeps asking until a valid move is entered.
    Handles: empty input, invalid words, single-letter shortcuts.

    Returns:
        str: One of 'rock', 'paper', 'scissors' (always lowercase).
    """
    while True:
        print("\n  Your options:  [R]ock  |  [P]aper  |  [S]cissors  |  [Q]uit")
        raw = input("  Your move  ➤  ").strip().lower()

        # Allow quit mid-game
        if raw in ("q", "quit", "exit"):
            return "quit"

        # Handle empty input
        if not raw:
            print("  ⚠️  Please enter a move. Don't be shy!")
            continue

        # Resolve single-letter alias (r → rock, p → paper, s → scissors)
        move = MOVE_ALIASES.get(raw, raw)

        # Validate the resolved move
        if move in VALID_MOVES:
            return move

        # Everything else is invalid
        print(f"  ❌  '{raw}' is not valid. Try: rock, paper, scissors (or r/p/s).")


# ---------------------------------------------------------------------------
# Delay & Personality
# ---------------------------------------------------------------------------

def show_thinking_delay() -> None:
    """
    Pause the game for 1–3 seconds while displaying a thinking message.
    Makes the AI feel natural instead of instant.
    """
    message = random.choice(THINKING_MESSAGES)
    print(f"\n  🤖  Computer: \"{message}\"")

    # Random delay between 1 and 3 seconds
    delay = random.uniform(1.0, 3.0)
    time.sleep(delay)


def get_pre_move_message() -> str:
    """
    Return a random message shown just before the AI reveals its move.

    Returns:
        str: A personality string.
    """
    return random.choice(PRE_MOVE_MESSAGES)


def get_result_message(result: str) -> str:
    """
    Return a personality message based on the round result.

    Args:
        result (str): 'player', 'computer', or 'draw'

    Returns:
        str: A reaction message string.
    """
    messages = RESULT_MESSAGES.get(result, ["..."])
    return random.choice(messages)


# ---------------------------------------------------------------------------
# Display Functions
# ---------------------------------------------------------------------------

def display_banner() -> None:
    """
    Print the welcome banner when the game starts.
    Uses ASCII art to give a polished first impression.
    """
    print()
    print("  " + "=" * 54)
    print("  🎮   ADAPTIVE ROCK  PAPER  SCISSORS  AI   🎮")
    print("  " + "=" * 54)
    print("  The computer learns your patterns. Can you fool it?")
    print("  " + "-" * 54)
    print()


def display_round_header(round_number: int) -> None:
    """
    Print a styled header before each round begins.

    Args:
        round_number (int): The current round number.
    """
    print()
    print(f"  {'─' * 20}  ROUND {round_number}  {'─' * 20}")


def display_moves(player_move: str, computer_move: str) -> None:
    """
    Show both moves side by side in a readable format.

    Args:
        player_move (str):   Player's chosen move.
        computer_move (str): Computer's chosen move.
    """
    player_display   = MOVE_ICONS.get(player_move, player_move.title())
    computer_display = MOVE_ICONS.get(computer_move, computer_move.title())

    print()
    print(f"  👤  You      →  {player_display}")
    print(f"  🤖  Computer →  {computer_display}")


def display_scoreboard(scores: dict) -> None:
    """
    Print the current score summary.

    Args:
        scores (dict): Keys: 'wins', 'losses', 'draws'
    """
    print()
    print("  " + "─" * 36)
    print(f"  📊  Score  |  You: {scores['wins']}  |  "
          f"AI: {scores['losses']}  |  Draws: {scores['draws']}")
    print("  " + "─" * 36)


def display_separator() -> None:
    """Print a blank line separator between rounds for readability."""
    print()

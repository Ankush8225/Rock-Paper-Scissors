"""
game.py — Main Game Loop
=========================
Orchestrates the entire gameplay session.

Responsibilities:
  - Manage the round-by-round loop
  - Get player move → trigger AI move → determine winner
  - Update scores and display scoreboard
  - Save each round to history
  - Handle "play again?" and graceful exit

Imports from our project:
  - ai       (AIBrain class)
  - history  (save_round)
  - utils    (display helpers, input, messages)
"""

from ai      import AIBrain
from history import save_round
from utils   import (
    get_player_move,
    show_thinking_delay,
    get_pre_move_message,
    get_result_message,
    display_round_header,
    display_moves,
    display_scoreboard,
    display_separator,
    MOVE_ICONS,
)


# ---------------------------------------------------------------------------
# Win / Loss / Draw Logic
# ---------------------------------------------------------------------------

# WINS_AGAINST[x] = the move that x BEATS
# e.g. WINS_AGAINST["paper"] = "rock"  → paper beats rock
WINS_AGAINST = {
    "rock":     "scissors",
    "paper":    "rock",
    "scissors": "paper",
}


def determine_winner(player_move: str, computer_move: str) -> str:
    """
    Compare both moves and decide the round result.

    Args:
        player_move   (str): Player's move.
        computer_move (str): Computer's move.

    Returns:
        str: 'player'   — player wins this round
             'computer' — computer wins this round
             'draw'     — both played the same move
    """
    if player_move == computer_move:
        return "draw"

    # Player wins if their move beats the computer's move
    if WINS_AGAINST[player_move] == computer_move:
        return "player"

    return "computer"


# ---------------------------------------------------------------------------
# Score Management
# ---------------------------------------------------------------------------

def create_scores() -> dict:
    """
    Create a fresh score dictionary for a new session.

    Returns:
        dict: {'wins': 0, 'losses': 0, 'draws': 0}
    """
    return {"wins": 0, "losses": 0, "draws": 0}


def update_scores(result: str, scores: dict) -> None:
    """
    Increment the correct score counter based on round result.

    Args:
        result (str):   'player', 'computer', or 'draw'.
        scores (dict):  The current score dictionary (modified in place).
    """
    if result == "player":
        scores["wins"]   += 1
    elif result == "computer":
        scores["losses"] += 1
    else:
        scores["draws"]  += 1


# ---------------------------------------------------------------------------
# Round Display
# ---------------------------------------------------------------------------

def display_round_result(result: str) -> None:
    """
    Print a clear win / loss / draw message for the current round.

    Args:
        result (str): 'player', 'computer', or 'draw'.
    """
    if result == "player":
        print("\n  🏆  You WIN this round!")
    elif result == "computer":
        print("\n  💀  Computer WINS this round!")
    else:
        print("\n  🤝  It's a DRAW!")

    # Print a personality message from the AI
    personality = get_result_message(result)
    print(f"  🤖  \"{personality}\"")


# ---------------------------------------------------------------------------
# Single Round
# ---------------------------------------------------------------------------

def play_round(
    ai_brain:     AIBrain,
    scores:       dict,
    history_data: list,
    round_number: int,
) -> tuple[bool, list]:
    """
    Execute one complete round of the game.

    Steps:
      1. Show round header
      2. Get player move (or quit)
      3. AI thinks → chooses move
      4. Reveal both moves
      5. Determine and display result
      6. Update scores
      7. Save round to history
      8. Show scoreboard

    Args:
        ai_brain     (AIBrain): The AI instance (carries move history).
        scores       (dict):    Current session score.
        history_data (list):    All-time match history (for saving).
        round_number (int):     Current round number.

    Returns:
        tuple:
          bool  — False if player typed 'quit', True to continue.
          list  — Updated history_data after saving this round.
    """
    display_round_header(round_number)

    # ── Step 1: Player chooses ──────────────────────────────────────────────
    player_move = get_player_move()

    if player_move == "quit":
        return False, history_data   # Signal to exit the game

    # ── Step 2: AI thinks ───────────────────────────────────────────────────
    # Remember the player's move BEFORE the AI decides
    # (AI sees every move the player makes, just like a human opponent)
    ai_brain.remember(player_move)

    show_thinking_delay()            # 1–3 second delay + thinking message

    pre_msg = get_pre_move_message()
    print(f"  🤖  \"{pre_msg}\"")

    computer_move = ai_brain.choose_move()

    # ── Step 3: Reveal moves ────────────────────────────────────────────────
    display_moves(player_move, computer_move)

    # ── Step 4: Determine winner ────────────────────────────────────────────
    result = determine_winner(player_move, computer_move)

    # ── Step 5: Display result ──────────────────────────────────────────────
    display_round_result(result)

    # ── Step 6: Update scores ───────────────────────────────────────────────
    update_scores(result, scores)
    display_scoreboard(scores)

    # ── Step 7: Save to history ─────────────────────────────────────────────
    history_data = save_round(player_move, computer_move, result, history_data)

    return True, history_data   # Continue playing


# ---------------------------------------------------------------------------
# Play Again Prompt
# ---------------------------------------------------------------------------

def ask_play_again() -> bool:
    """
    Ask the player if they want to play another round.

    Returns:
        bool: True to continue, False to exit.
    """
    while True:
        answer = input("\n  Play again? [Y]es / [N]o  ➤  ").strip().lower()

        if answer in ("y", "yes"):
            return True
        elif answer in ("n", "no", "q", "quit"):
            return False
        else:
            print("  ⚠️  Please enter Y or N.")


# ---------------------------------------------------------------------------
# Session Summary
# ---------------------------------------------------------------------------

def display_session_summary(scores: dict, ai_brain: AIBrain) -> None:
    """
    Print a final summary when the player quits or finishes.

    Shows final score and AI's analysis of the session.

    Args:
        scores   (dict):    Final session scores.
        ai_brain (AIBrain): AI instance with session stats.
    """
    stats = ai_brain.get_stats()

    print()
    print("  " + "=" * 54)
    print("  🎯  SESSION SUMMARY")
    print("  " + "=" * 54)
    print(f"  Rounds Played   :  {stats['total_rounds_analyzed']}")
    print(f"  Your Wins       :  {scores['wins']}")
    print(f"  AI's Wins       :  {scores['losses']}")
    print(f"  Draws           :  {scores['draws']}")

    # Show AI analysis only if there's enough data
    if stats["most_common_move"]:
        fav = stats["most_common_move"].title()
        print(f"\n  🤖  AI Analysis: You played {fav} the most.")

        move_counts = stats["move_counts"]
        for move, count in sorted(move_counts.items()):
            icon  = MOVE_ICONS.get(move, move.title())
            total = stats["total_rounds_analyzed"]
            pct   = int((count / total) * 100) if total else 0
            print(f"       {icon:<20}  {count} times  ({pct}%)")

    print()
    print("  Thanks for playing! Good luck next time. 👋")
    print("  " + "=" * 54)
    print()


# ---------------------------------------------------------------------------
# Game Entry Point
# ---------------------------------------------------------------------------

def start_game(history_data: list) -> None:
    """
    Start and manage the full game session.

    Creates a fresh AI brain and score tracker.
    Loops through rounds until the player quits.
    Displays the session summary at the end.

    Args:
        history_data (list): Previously loaded match history.
    """
    ai_brain     = AIBrain()          # Fresh AI for each session
    scores       = create_scores()    # Reset scores each session
    round_number = 1
    keep_playing = True

    print("\n  Let's play! Type your move or Q to quit at any time.\n")

    while keep_playing:
        # Play one round
        keep_playing, history_data = play_round(
            ai_brain=ai_brain,
            scores=scores,
            history_data=history_data,
            round_number=round_number,
        )

        if not keep_playing:
            break   # Player typed 'quit' mid-move

        round_number += 1
        display_separator()

        # Ask if they want another round
        keep_playing = ask_play_again()

    # Show final session stats
    display_session_summary(scores, ai_brain)

"""
ai.py — Adaptive AI Brain
==========================
Contains the AIBrain class responsible for:
  - Remembering every player move during the session
  - Detecting repeated move patterns
  - Finding the player's most-used move
  - Selecting the optimal counter-move
  - Injecting a 15% mistake to feel human-like

Design:
  Uses a Python class so that session state (history) is
  cleanly stored in one object — easy to reset or extend.

Imports from our project: utils (for VALID_MOVES only)
"""

import random
from collections import Counter

from utils import VALID_MOVES


# ---------------------------------------------------------------------------
# Win Map — what beats what
# ---------------------------------------------------------------------------

# BEATS[x] = the move that BEATS move x
# e.g. BEATS["rock"] = "paper"  → paper beats rock
BEATS = {
    "rock":     "paper",
    "paper":    "scissors",
    "scissors": "rock",
}

# LOSES_TO[x] = the move that LOSES to move x (inverse of BEATS)
# e.g. LOSES_TO["rock"] = "scissors"
LOSES_TO = {v: k for k, v in BEATS.items()}


# ---------------------------------------------------------------------------
# AIBrain Class
# ---------------------------------------------------------------------------

class AIBrain:
    """
    The adaptive AI that learns from the player's moves.

    Attributes:
        history (list): All player moves made this session.
        mistake_rate (float): Probability of intentional wrong move.
        min_history (int): Minimum rounds before pattern logic activates.
    """

    def __init__(self, mistake_rate: float = 0.15, min_history: int = 3):
        """
        Initialize the AI brain.

        Args:
            mistake_rate (float): Chance of making a wrong move (0.0–1.0).
                                  Default is 0.15 (15%).
            min_history (int):    Minimum moves stored before pattern
                                  analysis kicks in. Default is 3.
        """
        self.history      = []          # Stores all player moves this session
        self.mistake_rate = mistake_rate
        self.min_history  = min_history

    # -----------------------------------------------------------------------
    # Memory
    # -----------------------------------------------------------------------

    def remember(self, player_move: str) -> None:
        """
        Store the player's move in memory after each round.

        Args:
            player_move (str): One of 'rock', 'paper', 'scissors'.
        """
        self.history.append(player_move)

    # -----------------------------------------------------------------------
    # Pattern Analysis
    # -----------------------------------------------------------------------

    def get_most_common_move(self) -> str | None:
        """
        Find the move the player uses most often.

        Uses collections.Counter to tally move frequencies.

        Returns:
            str | None: Most common move, or None if history is empty.

        Example:
            history = ['rock', 'rock', 'paper', 'rock']
            → returns 'rock'
        """
        if not self.history:
            return None

        counter = Counter(self.history)
        # most_common(1) returns [(move, count)] — we grab [0][0]
        return counter.most_common(1)[0][0]

    def detect_pattern(self) -> str | None:
        """
        Look for simple repeated two-move patterns at the end of history.

        If the player's last 2 moves are the same, predict they'll
        play that move again.

        Returns:
            str | None: Predicted next move, or None if no clear pattern.

        Example:
            history = ['paper', 'scissors', 'rock', 'rock']
            → Last two are 'rock', 'rock' → predicts 'rock'
        """
        if len(self.history) < 2:
            return None

        last_move         = self.history[-1]
        second_last_move  = self.history[-2]

        # Simple pattern: player repeated the same move twice
        if last_move == second_last_move:
            return last_move

        return None  # No clear repeat pattern detected

    def predict_player_move(self) -> str:
        """
        Predict what the player will play next.

        Decision priority:
          1. detect_pattern()         — recent repetition is strongest signal
          2. get_most_common_move()   — fallback to overall favourite
          3. random.choice()          — if no history at all

        Returns:
            str: Predicted player move ('rock', 'paper', or 'scissors').
        """
        # Priority 1 — Recent repetition detected
        pattern_prediction = self.detect_pattern()
        if pattern_prediction:
            return pattern_prediction

        # Priority 2 — Most frequently used move
        frequent_move = self.get_most_common_move()
        if frequent_move:
            return frequent_move

        # Priority 3 — No data yet, guess randomly
        return random.choice(VALID_MOVES)

    # -----------------------------------------------------------------------
    # Move Selection
    # -----------------------------------------------------------------------

    def choose_optimal_move(self, predicted_player_move: str) -> str:
        """
        Return the move that beats the predicted player move.

        Args:
            predicted_player_move (str): What we think the player will play.

        Returns:
            str: The optimal counter-move.

        Example:
            predicted_player_move = 'rock'
            → returns 'paper' (paper beats rock)
        """
        return BEATS[predicted_player_move]

    def inject_mistake(self, optimal_move: str) -> str:
        """
        Occasionally play a non-optimal move to feel human.

        15% of the time, choose a random move that is NOT the optimal one.
        This keeps the AI beatable and realistic.

        Args:
            optimal_move (str): The AI's calculated best move.

        Returns:
            str: Either the optimal move or a random "mistake" move.
        """
        if random.random() < self.mistake_rate:
            # Pick any move except the optimal one
            wrong_moves = [m for m in VALID_MOVES if m != optimal_move]
            return random.choice(wrong_moves)

        return optimal_move  # 85% of the time: play the optimal move

    def choose_move(self) -> str:
        """
        Full AI decision pipeline — called once per round.

        Steps:
          1. Predict the player's next move
          2. Choose the move that beats it
          3. Possibly inject a human-like mistake
          4. Return the final move

        Returns:
            str: The move the AI has decided to play.
        """
        # Step 1 — Predict
        predicted = self.predict_player_move()

        # Step 2 — Choose optimal counter
        optimal = self.choose_optimal_move(predicted)

        # Step 3 — Maybe make a mistake
        final_move = self.inject_mistake(optimal)

        return final_move

    # -----------------------------------------------------------------------
    # Debug / Info
    # -----------------------------------------------------------------------

    def get_stats(self) -> dict:
        """
        Return a summary of the AI's analysis this session.
        Useful for displaying stats or future dashboard feature.

        Returns:
            dict: Contains move counts and prediction info.
        """
        return {
            "total_rounds_analyzed": len(self.history),
            "move_counts":           dict(Counter(self.history)),
            "most_common_move":      self.get_most_common_move(),
            "last_detected_pattern": self.detect_pattern(),
        }

# 🎮 Adaptive Rock Paper Scissors AI

> A Rock-Paper-Scissors game where the computer **thinks like a human** — it learns your patterns, makes predictions, and even makes small mistakes on purpose.

Built with **pure Python 3 standard libraries** — no external packages required.

---

## 📖 Project Description

Most Rock-Paper-Scissors games pick moves completely at random. This project is different.

The AI opponent:
- **Remembers every move** you make during the session
- **Detects patterns** (e.g. if you keep playing Rock, it starts playing Paper)
- **Displays thinking messages** before choosing (like a real person would)
- **Makes intentional mistakes** (~15% of the time) so it stays beatable
- **Saves match history** to a JSON file across sessions

This project was built as a Diploma CSE final project to demonstrate clean, modular Python programming without relying on any external libraries.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🎯 Basic Gameplay | Rock / Paper / Scissors with full win/loss/draw logic |
| 🧠 Pattern Recognition | AI uses `Counter` to find your most-used move |
| 💾 Session Memory | Every player move stored in a list during the game |
| ⏱️ Human-like Delay | 1–3 second "thinking" pause before AI picks |
| 💬 Personality Messages | AI reacts differently to wins, losses, and draws |
| 🎲 Intentional Mistakes | 15% chance AI ignores its own analysis |
| 📂 Match History | Every round auto-saved to `data/history.json` |
| 🛡️ Error Handling | Invalid input, empty input, corrupt/missing JSON all handled |
| 📊 Session Summary | Stats shown at the end of each session |

---

## 🗂️ Folder Structure

```
Adaptive-Rock-Paper-Scissors/
│
├── main.py          ← Run this to start the game
├── game.py          ← Game loop, round logic, score tracking
├── ai.py            ← AI brain: memory, patterns, move selection
├── history.py       ← JSON save/load for match history
├── utils.py         ← Input validation, display, messages
│
├── data/
│   └── history.json ← Auto-created on first run
│
├── README.md
└── requirements.txt
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| `Python 3` | Core programming language |
| `random` | Random move fallback, mistake injection |
| `time` | Thinking delay (sleep) |
| `json` | Match history persistence |
| `collections.Counter` | Move frequency analysis |
| `os` | File path and directory management |
| `datetime` | Timestamps on match records |

**No external packages.** `requirements.txt` is intentionally empty.

---

## ▶️ How to Run

### Prerequisites
- Python 3.10 or higher installed
- No pip install needed

### Steps

```bash
# 1. Navigate into the project folder
cd Adaptive-Rock-Paper-Scissors

# 2. Run the game
python main.py
```

That's it. The `data/` folder and `history.json` are created automatically.

---

## 🕹️ Sample Gameplay

```
  ======================================================
  🎮   ADAPTIVE ROCK  PAPER  SCISSORS  AI   🎮
  ======================================================
  The computer learns your patterns. Can you fool it?
  ------------------------------------------------------

  📂  Loaded 12 previous game(s) from history.
       Your all-time record  →  Wins: 5  |  Losses: 6  |  Draws: 1

  🧠  The AI learns your patterns as you play.
  💡  Tip: Mix up your moves to keep it guessing!

  Let's play! Type your move or Q to quit at any time.

  ────────────────────  ROUND 1  ────────────────────

  Your options:  [R]ock  |  [P]aper  |  [S]cissors  |  [Q]uit
  Your move  ➤  rock

  🤖  Computer: "Hmm..."

  🤖  "I've made my decision."
  👤  You      →  🪨  Rock
  🤖  Computer →  📄  Paper

  💀  Computer WINS this round!
  🤖  "I predicted that!"

  ────────────────────────────────────────
  📊  Score  |  You: 0  |  AI: 1  |  Draws: 0
  ────────────────────────────────────────

  Play again? [Y]es / [N]o  ➤  n

  ======================================================
  🎯  SESSION SUMMARY
  ======================================================
  Rounds Played   :  1
  Your Wins       :  0
  AI's Wins       :  1
  Draws           :  0

  🤖  AI Analysis: You played Rock the most.
       🪨  Rock     1 times  (100%)

  Thanks for playing! Good luck next time. 👋
  ======================================================
```

---

## 📂 JSON History Format

Each round is stored as a JSON record:

```json
[
  {
    "date": "2026-07-27 21:05:12",
    "player_move": "rock",
    "computer_move": "paper",
    "winner": "computer"
  },
  {
    "date": "2026-07-27 21:05:40",
    "player_move": "scissors",
    "computer_move": "scissors",
    "winner": "draw"
  }
]
```

---

## 🧠 How the AI Works

```
Player enters move
       │
       ▼
Store in history list
       │
       ▼
Enough data? (≥ 3 moves)
   ├─ NO  → random move
   └─ YES ▼
       │
Check last-2-move repeat pattern
   ├─ Pattern found → predict that move
   └─ No pattern   → use Counter → most frequent move
       │
       ▼
Choose move that BEATS the prediction
       │
       ▼
15% chance → pick a wrong move instead (human mistake)
       │
       ▼
Show thinking delay (1–3 seconds)
       │
       ▼
Reveal final move
```

---

## 🚀 Future Improvements

These features are **not implemented yet** but the code is structured to support them:

| Feature | Notes |
|---|---|
| 🎯 Difficulty Levels | `AIBrain(mistake_rate=0.30)` for Easy, `0.05` for Hard |
| 🏆 Best of 3 / Best of 5 | Add `target_wins` param to `start_game()` |
| 🎨 Colorful Console | Add `colorama` package + color constants in `utils.py` |
| 🖥️ Tkinter GUI | Wrap `game.py` functions in a `tk.Frame` class |
| 🔊 Sound Effects | Use `playsound` on win/loss events |
| 📊 Statistics Dashboard | Use `history_data` + `Counter` to build a stats screen |

---

## 👨‍💻 Author

Built as a Diploma CSE final project.  
Demonstrates: OOP, file I/O, pattern recognition, modular design, PEP 8, and clean Python fundamentals.

---

## 📄 License

This project is open source and available under the [MIT License](https://opensource.org/licenses/MIT).

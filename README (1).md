# CS3081: Artificial Intelligence — Assignment 1
## Tic-Tac-Toe: Unbeatable AI using Minimax + Alpha-Beta Pruning

**Effat University · Computer Science Department · Spring 2026**  
**Instructor:** Dr. Naila Marir

---

## 📋 Overview

This project implements an unbeatable Tic-Tac-Toe AI using the **Minimax algorithm with Alpha-Beta Pruning**. The AI plays optimally — the best a human opponent can ever achieve is a draw.

---

## 🚀 How to Run

```bash
# Install dependencies
pip install -r requirements.txt

# Play against the AI
python runner.py
```

---

## 🧠 Implementation Approach

### 1. `player(board)`
Determines whose turn it is by counting X's and O's on the board. Since X always goes first:
- If `count(X) == count(O)` → it's **X's turn**
- If `count(X) > count(O)` → it's **O's turn**

### 2. `actions(board)`
Scans every cell (i, j) and collects all positions where the cell is `EMPTY`. Returns them as a set of tuples.

### 3. `result(board, action)`
Creates a **deep copy** of the board using `copy.deepcopy()` to ensure the original is never modified (critical for Minimax to explore independent branches), then places the current player's mark at `(i, j)`.

### 4. `winner(board)`
Checks all **8 winning lines**:
- 3 horizontal rows
- 3 vertical columns
- Main diagonal (top-left → bottom-right)
- Anti-diagonal (top-right → bottom-left)

Returns `X`, `O`, or `None`.

### 5. `terminal(board)`
Returns `True` if:
- A winner exists, **OR**
- All 9 cells are filled (tie — no `EMPTY` cells remain)

Otherwise returns `False`.

### 6. `utility(board)`
Maps the game outcome to a numeric score:
- `+1` → X has won
- `-1` → O has won
- `0`  → Tie

### 7. `minimax(board)` — with Alpha-Beta Pruning (Bonus)

The AI uses **Minimax** with **Alpha-Beta Pruning** for efficiency:

- **X** is the **maximizing player** — always tries to get the highest utility score (+1)
- **O** is the **minimizing player** — always tries to get the lowest utility score (-1)

The algorithm recursively explores all possible game states, propagating scores back up the tree:

```
minimax(board):
  if X's turn → find action with maximum min_value()
  if O's turn → find action with minimum max_value()
```

---

## ✂️ Bonus: Alpha-Beta Pruning

Standard Minimax explores every possible game state — up to **9! = 362,880** nodes for Tic-Tac-Toe. Alpha-Beta Pruning reduces this significantly by skipping branches that cannot affect the final decision.

**Two parameters track the search:**
- `alpha` = the best score **X** (maximizer) can already guarantee (starts at −∞)
- `beta`  = the best score **O** (minimizer) can already guarantee (starts at +∞)

**Pruning rules:**
- **Beta cutoff** (in `max_value`): If the current score ≥ beta, the minimizer (O) would never allow this branch — **prune it**.
- **Alpha cutoff** (in `min_value`): If the current score ≤ alpha, the maximizer (X) would never allow this branch — **prune it**.

**Early exit optimization:** If the AI finds a move with score = +1 (X wins) or −1 (O wins), it stops immediately — there's no point looking for a "more winning" move.

**Result:** Alpha-Beta reduces explored nodes from O(b^d) to approximately O(b^(d/2)), making the AI respond almost instantly even from the first move.

---

## 🧩 Challenges & Solutions

| Challenge | Solution |
|-----------|----------|
| Minimax exploring same branch multiple times | Alpha-Beta pruning cuts redundant branches |
| Modifying original board during recursion | Used `copy.deepcopy()` in `result()` |
| AI slow on first move (most branches open) | Added early exit when winning move found (score = ±1) |
| Correctly identifying all win conditions | Checked all 8 lines: 3 rows + 3 cols + 2 diagonals |

---

## 📁 File Structure

```
tictactoe/
├── tictactoe.py       ← AI implementation (all 7 functions)
├── runner.py          ← Graphical interface (unmodified)
├── requirements.txt   ← Dependencies (pygame)
├── OpenSans-Regular.ttf
└── README.md          ← This file
```

---

## ✅ Test Results

All functions verified with the assignment test suite:

| Function | Status |
|----------|--------|
| `player()` | ✅ Pass |
| `actions()` | ✅ Pass |
| `result()` | ✅ Pass |
| `winner()` | ✅ Pass |
| `terminal()` | ✅ Pass |
| `utility()` | ✅ Pass |
| `minimax()` | ✅ Pass |

> **The AI is unbeatable.** Optimal play by both sides always results in a tie. Any mistake by the human player is exploited immediately.

---

*CS3081 Artificial Intelligence — Assignment 1 — Spring 2026*

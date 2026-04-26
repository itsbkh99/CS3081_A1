"""
Tic Tac Toe Player
CS3081: Artificial Intelligence — Assignment 1
Implementation: Minimax with Alpha-Beta Pruning
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    All 9 cells are empty at the start.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns the player who has the next turn on a board.

    Logic:
    - X always goes first on an empty board.
    - Count total X's and O's placed so far.
    - If X count == O count -> it's X's turn (equal moves made).
    - If X count > O count -> it's O's turn (X went last).
    """
    x_count = sum(row.count(X) for row in board)
    o_count = sum(row.count(O) for row in board)

    if x_count == o_count:
        return X
    else:
        return O


def actions(board):
    """
    Returns a set of all possible actions (i, j) available on the board.

    An action is a tuple (row, col) where the cell is EMPTY.
    """
    possible_actions = set()
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                possible_actions.add((i, j))
    return possible_actions


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.

    Uses copy.deepcopy() to avoid modifying the original board.
    Raises an exception if the action is invalid.
    """
    i, j = action

    if i not in range(3) or j not in range(3):
        raise Exception(f"Invalid action: ({i},{j}) is out of bounds.")
    if board[i][j] != EMPTY:
        raise Exception(f"Invalid action: cell ({i},{j}) is already occupied.")

    new_board = copy.deepcopy(board)
    new_board[i][j] = player(board)
    return new_board


def winner(board):
    """
    Returns the winner of the game if there is one (X or O), otherwise None.

    Checks all 8 winning lines:
    - 3 horizontal rows
    - 3 vertical columns
    - 2 diagonals
    """
    # Check rows
    for row in board:
        if row[0] == row[1] == row[2] and row[0] is not None:
            return row[0]

    # Check columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] is not None:
            return board[0][col]

    # Check main diagonal (top-left to bottom-right)
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] is not None:
        return board[0][0]

    # Check anti-diagonal (top-right to bottom-left)
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] is not None:
        return board[0][2]

    return None


def terminal(board):
    """
    Returns True if the game is over, False otherwise.

    Game is over if:
    1. There is a winner, OR
    2. All 9 cells are filled (tie).
    """
    if winner(board) is not None:
        return True

    for row in board:
        if EMPTY in row:
            return False

    return True


def utility(board):
    """
    Returns the utility value of a terminal board state.
     1 if X has won
    -1 if O has won
     0 if it is a tie
    """
    w = winner(board)
    if w == X:
        return 1
    elif w == O:
        return -1
    else:
        return 0


def max_value(board, alpha, beta):
    """
    Returns the maximum achievable utility for X (maximizing player).
    Alpha-Beta pruning:
      alpha = best value X can already guarantee
      beta  = best value O can already guarantee
    Prune when alpha >= beta (O would never allow this branch).
    """
    if terminal(board):
        return utility(board)

    v = -math.inf
    for action in actions(board):
        v = max(v, min_value(result(board, action), alpha, beta))
        alpha = max(alpha, v)
        if alpha >= beta:
            break  # Beta cutoff — prune remaining branches
    return v


def min_value(board, alpha, beta):
    """
    Returns the minimum achievable utility for O (minimizing player).
    Alpha-Beta pruning:
      alpha = best value X can already guarantee
      beta  = best value O can already guarantee
    Prune when alpha >= beta (X would never allow this branch).
    """
    if terminal(board):
        return utility(board)

    v = math.inf
    for action in actions(board):
        v = min(v, max_value(result(board, action), alpha, beta))
        beta = min(beta, v)
        if alpha >= beta:
            break  # Alpha cutoff — prune remaining branches
    return v


def minimax(board):
    """
    Returns the optimal action (i, j) for the current player on the board.

    Uses Minimax with Alpha-Beta Pruning:
    - X is the MAXIMIZING player (wants score = 1)
    - O is the MINIMIZING player (wants score = -1)

    Returns None if the board is terminal (game already over).
    """
    if terminal(board):
        return None

    current_player = player(board)
    best_action = None

    if current_player == X:
        best_score = -math.inf
        for action in actions(board):
            score = min_value(result(board, action), -math.inf, math.inf)
            if score > best_score:
                best_score = score
                best_action = action
                if best_score == 1:
                    break  # Can't do better than winning — stop early

    else:
        best_score = math.inf
        for action in actions(board):
            score = max_value(result(board, action), -math.inf, math.inf)
            if score < best_score:
                best_score = score
                best_action = action
                if best_score == -1:
                    break  # Can't do better than winning for O — stop early

    return best_action

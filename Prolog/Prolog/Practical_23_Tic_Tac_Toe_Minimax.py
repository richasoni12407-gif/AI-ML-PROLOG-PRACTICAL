# Practical 23: Tic-Tac-Toe agent using Minimax

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6)
]

def winner(board, player):
    return any(all(board[i] == player for i in line)
               for line in WIN_LINES)

def minimax(board, player):
    if winner(board, "X"):
        return 1
    if winner(board, "O"):
        return -1
    if " " not in board:
        return 0

    scores = []
    next_player = "O" if player == "X" else "X"

    for i in range(9):
        if board[i] == " ":
            board[i] = player
            scores.append(minimax(board, next_player))
            board[i] = " "

    return max(scores) if player == "X" else min(scores)

board = [" "] * 9
best_move = None
best_score = -2

for i in range(9):
    if board[i] == " ":
        board[i] = "X"
        score = minimax(board, "O")
        board[i] = " "
        if score > best_score:
            best_score = score
            best_move = i

print("Best move for X (position 1-9):", best_move + 1)

# Tic-Tac-Toe using Minimax

board = [""] * 9

def winner(b):
    wins = [
        (0,1,2), (3,4,5), (6,7,8),
        (0,3,6), (1,4,7), (2,5,8),
        (0,4,8), (2,4,6)
    ]

    for a, c, d in wins:
        if b[a] == b[c] == b[d] != "":
            return b[a]

    return None

def minimax(b, is_max):
    w = winner(b)

    if w == "X":
        return 1
    if w == "O":
        return -1
    if "" not in b:
        return 0

    if is_max:
        best = -999
        for i in range(9):
            if b[i] == "":
                b[i] = "X"
                best = max(best, minimax(b, False))
                b[i] = ""
        return best

    else:
        best = 999
        for i in range(9):
            if b[i] == "":
                b[i] = "O"
                best = min(best, minimax(b, True))
                b[i] = ""
        return best

# Find best move for X
best_score = -999
best_move = -1

for i in range(9):
    if board[i] == "":
        board[i] = "X"
        score = minimax(board, False)
        board[i] = ""

        if score > best_score:
            best_score = score
            best_move = i

print("Best Move:", best_move)
print("Best Score:", best_score)

#---------OUTPUT-------------
# Best Move: 0
# Best Score: 0
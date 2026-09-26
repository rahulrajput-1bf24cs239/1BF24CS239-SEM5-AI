import math

# Board
board = [" "] * 9


def print_board():
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()


def check_winner():
    winning_positions = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_positions:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]

    if " " not in board:
        return "DRAW"

    return None


def minimax(is_maximizing):
    result = check_winner()

    if result == "X":
        return 1

    if result == "O":
        return -1

    if result == "DRAW":
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(False)
                board[i] = " "
                best_score = max(best_score, score)

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(True)
                board[i] = " "
                best_score = min(best_score, score)

        return best_score


def best_move(player):
    best_score = -math.inf if player == "X" else math.inf
    move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = player

            if player == "X":
                score = minimax(False)
                if score > best_score:
                    best_score = score
                    move = i
            else:
                score = minimax(True)
                if score < best_score:
                    best_score = score
                    move = i

            board[i] = " "

    return move


# AI vs AI
print("TIC TAC TOE - AI VS AI")

print_board()

while True:

    # X AI
    move = best_move("X")
    board[move] = "X"

    print("AI X plays:", move + 1)
    print_board()

    result = check_winner()

    if result:
        break

    # O AI
    move = best_move("O")
    board[move] = "O"

    print("AI O plays:", move + 1)
    print_board()

    result = check_winner()

    if result:
        break


# Result
if result == "DRAW":
    print("Game Draw!")
else:
    print("Winner:", result)

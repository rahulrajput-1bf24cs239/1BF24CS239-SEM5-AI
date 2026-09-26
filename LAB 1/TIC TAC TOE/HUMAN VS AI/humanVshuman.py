import math

board = [" "] * 9


def print_board():
    print()
    print(" " + board[0] + " | " + board[1] + " | " + board[2])
    print("---+---+---")
    print(" " + board[3] + " | " + board[4] + " | " + board[5])
    print("---+---+---")
    print(" " + board[6] + " | " + board[7] + " | " + board[8])
    print()


def check_winner():
    wins = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]

    if " " not in board:
        return "DRAW"

    return None


def minimax(is_ai):
    result = check_winner()

    if result == "O":
        return 1
    if result == "X":
        return -1
    if result == "DRAW":
        return 0

    if is_ai:
        best_score = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False)
                board[i] = " "
                best_score = max(best_score, score)

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True)
                board[i] = " "
                best_score = min(best_score, score)

        return best_score


def ai_move():
    best_score = -math.inf
    move = 0

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"

            score = minimax(False)

            board[i] = " "

            if score > best_score:
                best_score = score
                move = i

    board[move] = "O"


# Main game
print("TIC TAC TOE")
print("You are X")
print("AI is O")

print_board()

while True:

    # Human turn
    while True:
        try:
            position = int(input("Enter your position (1-9): "))

            if position < 1 or position > 9:
                print("Enter a number from 1 to 9.")
            elif board[position - 1] != " ":
                print("Position already occupied.")
            else:
                board[position - 1] = "X"
                break

        except ValueError:
            print("Please enter a number.")

    print_board()

    result = check_winner()

    if result:
        break

    # AI turn
    print("AI is thinking...")
    ai_move()

    print("AI played:")
    print_board()

    result = check_winner()

    if result:
        break


# Final result
if result == "X":
    print("You WIN!")
elif result == "O":
    print("AI WINS!")
else:
    print("DRAW!")

import numpy as np
import random

# Create an empty 3x3 board
def create_board():
    return np.zeros((3, 3), dtype=int)

# Get all empty positions on the board
def possibilities(board):
    return [(i, j) for i in range(3) for j in range(3) if board[i][j] == 0]

# Place the player's mark at a random available position
def random_place(board, player):
    available = possibilities(board)
    if available:
        move = random.choice(available)
        board[move] = player
    return board

# Check row win
def row_win(board, player):
    for row in board:
        if np.all(row == player):
            return True
    return False

# Check column win
def col_win(board, player):
    for col in board.T:  # transpose for columns
        if np.all(col == player):
            return True
    return False

# Check diagonal win
def diag_win(board, player):
    if np.all(np.diag(board) == player) or np.all(np.diag(np.fliplr(board)) == player):
        return True
    return False

# Count almost wins (2 marks + 1 empty in a line)
def count_almost_wins(board, player):
    count = 0
    # Rows
    for row in board:
        if list(row).count(player) == 2 and list(row).count(0) == 1:
            count += 1
    # Columns
    for col in board.T:
        if list(col).count(player) == 2 and list(col).count(0) == 1:
            count += 1
    # Diagonals
    diag1 = list(np.diag(board))
    diag2 = list(np.diag(np.fliplr(board)))
    if diag1.count(player) == 2 and diag1.count(0) == 1:
        count += 1
    if diag2.count(player) == 2 and diag2.count(0) == 1:
        count += 1
    return count

# Pretty print board with X and O
def print_board(board):
    symbols = {0: " ", 1: "O", 2: "X"}
    for row in board:
        print("|".join(symbols[val] for val in row))
        print("-" * 5)

# Evaluate the board to determine winner or draw
def evaluate(board, last_winner=None):
    winner = 0
    for player in [1, 2]:
        if row_win(board, player) or col_win(board, player) or diag_win(board, player):
            return player

    # No winner yet
    if np.all(board == 0):  # all zero, no moves played
        print("\nError: No game played!")
        return "no_game"

    if np.all(board != 0):  # board full, no winner → deadlock or tie
        # Deadlock check
        p1_score = count_almost_wins(board, 1)
        p2_score = count_almost_wins(board, 2)

        if p1_score > p2_score:
            return 1
        elif p2_score > p1_score:
            return 2
        else:  # tie → fallback to last winner if exists
            if last_winner is not None:
                return last_winner
            else:
                return -1  # true draw
    return 0

# Main game loop
def play_game():
    last_winner = None
    while True:  # repeat until a permanent winner is found
        board = create_board()
        winner = 0
        turns = 0

        while winner == 0:
            for player in [1, 2]:
                board = random_place(board, player)
                print(f"\nPlayer {player} move:")
                print_board(board)

                winner = evaluate(board, last_winner)
                turns += 1

                if winner != 0:
                    break
                if turns == 9:  # board full
                    break

        if winner == -1:
            print("\nGame Drawn!")
        elif winner == "no_game":
            print("\nError: No moves played. Game terminated.")
            break
        else:
            print(f"\nPlayer {winner} wins!")
            last_winner = winner

        # Reset board if no winner (-1) or tie chosen by last_winner
        if winner in [-1, "no_game"]:
            break
        elif winner == last_winner:  # permanent winner found
            break
        else:
            print("\nRestarting game due to tie...\n")

# Run the game
if __name__ == "__main__":
    play_game()

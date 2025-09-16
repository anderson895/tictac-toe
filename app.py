import numpy as np
import random

# Create a 3x3 board
def create_board():
    return np.zeros((3, 3), dtype=int)

# Check empty positions
def possibilities(board):
    l = []
    for i in range(3):
        for j in range(3):
            if board[i][j] == 0:
                l.append((i, j))
    return l

# Place a mark randomly
def random_place(board, player):
    selection = possibilities(board)
    current_loc = random.choice(selection)
    board[current_loc] = player
    return board

# Check row win
def row_win(board, player):
    for x in range(3):
        if all([board[x, y] == player for y in range(3)]):
            return True
    return False

# Check column win
def col_win(board, player):
    for x in range(3):
        if all([board[y, x] == player for y in range(3)]):
            return True
    return False

# Check diagonal win
def diag_win(board, player):
    if all([board[i, i] == player for i in range(3)]):
        return True
    if all([board[i, 2 - i] == player for i in range(3)]):
        return True
    return False

# Evaluate winner
def evaluate(board):
    winner = 0
    for player in [1, 2]:
        if row_win(board, player) or col_win(board, player) or diag_win(board, player):
            winner = player
    if np.all(board != 0) and winner == 0:  # if board full and no winner
        return -1
    return winner

# Main game function
def play_game():
    board = create_board()
    winner = 0
    moves = 0
    print(board)
    
    while winner == 0:
        for player in [1, 2]:
            board = random_place(board, player)
            print("\nBoard after Player", player, "move:")
            print(board)
            moves += 1
            winner = evaluate(board)
            if winner != 0:
                break
    if winner == -1:
        print("Game Draw!")
    else:
        print("Player", winner, "wins!")

# Run the game
play_game()

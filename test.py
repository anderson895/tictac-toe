import numpy as np
import random

# Gumawa ng empty 3x3 board
def create_board():
    x = 3
    y = 3
    boardinit = np.zeros((x, y))   
    board = boardinit.astype(int)  
    return board


# Kunin lahat ng bakanteng posisyon sa board
def possibilities(board):
    x = [] # empty square'
    for i in range(3):
        for j in range(3):
            if board[i][j] == 0:
                x.append((i, j))
    return x

# Ilagay ang player's mark sa random available na posisyon
def random_place(board, player):
    x = possibilities(board) 
    if len(x) > 0:
        move = random.choice(x)
        board[move[0]][move[1]] = player 
    return board


# Check row win
# p = player
# b = board
def row_win(b, p):
    for row in b:
        if np.all(row == p):
            return True
    return False

# Check column win
# p = player
# b = board
def col_win(b, p):
    for col in b.T: 
        if np.all(col == p):
            return True
    return False


# Check diagonal win
# p = player
# b = board
def diag_win(b, p):
    diag_b=np.all(np.diag(b) == p)
    diag_fliplr=np.all(np.diag(np.fliplr(b)) == p)
    if diag_b or diag_fliplr:
        return True
    return False

# Count almost wins (2 marks + 1 empty in a line)
# p = player
# b = board
# player_c = player count
# empty_c = empty count
def cnt_almost_wins(b, p):
    def is_almost_win(line):
        line_p=np.count_nonzero(line == p) == 2
        line_o=np.count_nonzero(line == 0) == 1
        return line_p and line_o

    count = 0

    # Rows and columns
    for i in range(3):
        if is_almost_win(b[i, :]):  
            count += 1
        if is_almost_win(b[:, i]): 
            count += 1

    # Diagonals
    if is_almost_win(np.diag(b)):
        count += 1
    if is_almost_win(np.diag(np.fliplr(b))):
        count += 1

    return count

# Pretty print board with X and O
# B = board
# RS = pyesa on row
def print_board(b):
    pyesa = {0: " ", 1: "O", 2: "X"}
    for row in b:
        rs = []
        for i in row:             
            rs.append(pyesa[i])
        print("|".join(rs)) 
        print("-" * 5)


# Evaluate the board to determine winner or draw
# b = board
# lw = last game's winner for tie-breaker and the default value is None
# p = player

def evaluate(b, lw=None):
    player1=1
    player2=2
    for p in [player1, player2]:
        if row_win(b, p):
            return p
        elif col_win(b, p):
            return p
        elif diag_win(b, p):
            return p

    if np.all(b != 0):  # Board full, no winner
        player1_score = cnt_almost_wins(b, player1)
        player2_score = cnt_almost_wins(b, player2)
        if player1_score > player2_score:
            return player1
        elif player2_score > player1_score:
            return player2
        else:
            return lw if lw is not None else -1  
    return 0 

# Main game loop
# lw= last winner
# b = game board
# p = player
# Main game loop
def play_game():
    lw = None
    while True:  
        turns = 0
        won = 0
        b = create_board()
       
        while won == 0:
            for p in [1, 2]:
                b = random_place(b, p)
                print(f"\nPlayer {p} move:")
                print_board(b)

                won = evaluate(b, lw)
                turns += 1

                if won != 0:
                    break
                if turns == 9:  # board full meaning max 9 moves
                    break

        if won == -1:  # true draw
            print("\n The Game is Draw")
            input(" Pressss Enter to restart the game.....")
            continue   # restart game loop

        elif won == "no_game_yet":
            break
        else:
            print(f"\n Winner Player {won}")
            lw = won

        # Stop game if the winners found
        if won == lw:
            break


# Run the game
if __name__ == "__main__":
    play_game()

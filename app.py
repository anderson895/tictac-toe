import random
import numpy


def create_board():
    x = 3
    y = 3
    boardinit = numpy.zeros((x, y))   
    board = boardinit.astype(int)  
    return board

def possibilities(board):
    x = [] 
    for i in range(3):
        for j in range(3):
            if board[i][j] == 0:
                x.append((i, j))
    return x

def random_place(board, player):
    x = possibilities(board) 
    if len(x) > 0:
        move = random.choice(x)
        board[move[0]][move[1]] = player 
    return board



def row_win(b, p):
    for row in b:
        if numpy.all(row == p):
            return True
    return False


def col_win(b, p):
    for col in b.T: 
        if numpy.all(col == p):
            return True
    return False

def diag_win(b, p):
    diag_b=numpy.all(numpy.diag(b) == p)
    diag_fliplr=numpy.all(numpy.diag(numpy.fliplr(b)) == p)
    if diag_b or diag_fliplr:
        return True
    return False


def cnt_almost_wins(b, p):
    def is_almost_win(line):
        line_p=numpy.count_nonzero(line == p) == 2
        line_o=numpy.count_nonzero(line == 0) == 1
        return line_p and line_o

    count = 0

    for i in range(3):
        if is_almost_win(b[i, :]):  
            count += 1
        if is_almost_win(b[:, i]): 
            count += 1

    if is_almost_win(numpy.diag(b)):
        count += 1
    if is_almost_win(numpy.diag(numpy.fliplr(b))):
        count += 1

    return count


def print_board(b):
    pyesa = {0: " ", 1: "1", 2: "2"}
    for row in b:
        rs = []
        for i in row:             
            rs.append(pyesa[i])
        print("|".join(rs)) 
        print("-" * 5)



def evaluate(b, lw):
    lw=None
    player1=1
    player2=2
    for p in [player1, player2]:
        if row_win(b, p):
            return p
        elif col_win(b, p):
            return p
        elif diag_win(b, p):
            return p

    if numpy.all(b != 0):  
        player1_score = cnt_almost_wins(b, player1)
        player2_score = cnt_almost_wins(b, player2)
        if player1_score > player2_score:
            return player1
        elif player2_score > player1_score:
            return player2
        else:
            return lw if lw is not None else -1  
    return 0 


def play_game():
    lw = None
    while True:  
        turns = 0
        won = 0
        b = create_board()
       
        while won == 0:
            for p in [1, 2]:
                b = random_place(b, p)
                print(f"\n Player {p} move:")
                print_board(b)

                won = evaluate(b, lw)
                turns += 1

                if won != 0:
                    break
                if turns == 9:  
                    break

        if won == -1:  
            print("\n The Game is Draw")
            input(" Pressss Enter to restart the game.....")
            continue  

        elif won == "no_game_yet":
            print("\n No game played!")
            break
        else:
            print(f"\n Winner Player {won}")
            lw = won

        if won == lw:
            break


# Run the game
if __name__ == "__main__":
    play_game()

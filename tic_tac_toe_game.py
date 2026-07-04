
#initializing board
import random
board = [
    [1, 2, 3],
    [4, 'X', 6],
    [7, 8, 9]
]


#defining function
def display_board(board):
    print("+-------+-------+-------+")
    print(f"|   {board[0][0]}   |   {board[0][1]}   |   {board[0][2]}   |")
    print("|       |       |       |")
    print("+-------+-------+-------+")
    print(f"|   {board[1][0]}   |   {board[1][1]}   |   {board[1][2]}   |")
    print("|       |       |       |")
    print("+-------+-------+-------+")
    print(f"|   {board[2][0]}   |   {board[2][1]}   |   {board[2][2]}   |")
    print("|       |       |       |")
    print("+-------+-------+-------+")
display_board(board)

#User data
def enter_move(board):
    move = int(input("Enter your move (1-9): "))
    if move < 1 or move > 9:
        print("Invalid move! Enter a number from 1 to 9.")
    elif move == 1:
        board[0][0] = 'O'
    elif move == 2:
        board[0][1] = 'O'
    elif move == 3:
        board[0][2] = 'O'

    elif move == 4:
        board[1][0] = 'O'

    elif move == 5:
        print("This square is already occupied!")

    elif move == 6:
        board[1][2] = 'O'
    elif move == 7:
        board[2][0] = 'O'
    elif move == 8:
        board[2][1] = 'O' 
    elif move == 9:
        board[2][2] = 'O'           




def make_list(board):
    free = []

    for row in range(3):
        for col in range(3):
            if board[row][col] != 'X' and board[row][col] != 'O':
                free.append((row, col))
    print("Following are free spaces:",free)
    return free
def draw_move(board):
    free = make_list(board)
    row, col = random.choice(free)
    board[row][col] = 'X'

def victory_for(board, sign):

    # Check rows
    for row in range(3):
        if board[row][0] == sign and board[row][1] == sign and board[row][2] == sign:
            return True

    # Check columns
    for col in range(3):
        if board[0][col] == sign and board[1][col] == sign and board[2][col] == sign:
            return True

    # Check diagonals
    if board[0][0] == sign and board[1][1] == sign and board[2][2] == sign:
        return True

    if board[0][2] == sign and board[1][1] == sign and board[2][0] == sign:
        return True

    return False


while True:

    display_board(board)

    enter_move(board)

    if victory_for(board, 'O'):
        display_board(board)
        print("You win!")
        break

    draw_move(board)

    if victory_for(board, 'X'):
        display_board(board)
        print("Computer wins!")
        break
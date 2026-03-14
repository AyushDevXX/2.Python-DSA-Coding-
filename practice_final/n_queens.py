def print_board(board):
    for i in range(len(board)):
        for j in range(len(board[0])):
            print(board[j][j], end=" ")
        print()


def is_safe(board, row, col):
    # vertically up check
    for i in range(row-1, -1, -1):
        if board[i][col] == "Q":
            return False
        
    # diagonally left up check
    for i, j in zip(range(row-1, -1, -1), range(col-1, -1, -1)):
        if board[i][j] == "Q":
            return False
        
    # diagonally right up check
    for i, j in zip(range(row-1, -1, -1), range(col+1, len(board))):
        if board[i][j] == "Q":
            return False
        
    return True



def n_queens(board, row):

    if row == len(board):
        print_board(board)
        print("---------------------------")
        return
    
    for col in range(len(board[0])):
        if is_safe(board, row, col):
            board[row][col] = "Q"
            n_queens(board, row+1)
            board[row][col] = "."


n = 3
board = [['.' for i in range(n)] for i in range(n)]





n_queens(board, 0)
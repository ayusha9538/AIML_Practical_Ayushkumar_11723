# Experiment 12: Implement the N-Queens problem in Python using backtracking, ensuring no two queens attack each other. 




def is_safe(board, row, col, n):
    for i in range(row):
        if board[i] == col or abs(board[i] - col) == abs(i - row):
            return False
    return True

def solve(board, row, n):
    if row == n:
        print_board(board, n)
        return

    for col in range(n):
        if is_safe(board, row, col, n):
            board[row] = col
            solve(board, row + 1, n)

def print_board(board, n):
    for i in range(n):
        for j in range(n):
            print("Q" if board[i] == j else ".", end=" ")
        print()
    print()

n = 4
board = [-1] * n
solve(board, 0, n)

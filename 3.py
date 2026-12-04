board = []
squares = 0

while True:
    t = input()
    if t == "":
        break
    board.append(t)

row = 0
column = 0
while row < len(board):
    while column < len(board[row]):
        if board[row][column] == "#":
            for i in range(column+1, len(board[row])):
                if board[row][i] == "#":
                    distance = i - column
                    if row+distance < len(board) and board[row+distance][column] == "#" and board[row+distance][i] == "#":
                        squares += 1
        column += 1
    column = 0
    row += 1


def check_square(row, column, squares):
    if board[row][column] == "#":
        for i in range(column+1, len(board[row])):
            # finding the next # and finding the distance

            # if its not too far to the right and it's a hash:
            if board[row][i] == "#":
                distance = i - column
                if row+distance < len(board):
                    if board[row+distance][column] == "#" and board[row+distance][column+distance] == "#":
                        squares += 1
                        check_square(row, i, squares)
                        # don't return check_square because one has can be part of multiple squares
    if column + 1 == len(board[row]):
        # if the one to the right is too much, go down instead
        if row + 1 == len(board):
            return squares
        return check_square(row+1, 0, squares)
    return check_square(row, column+1, squares)


#print(check_square(0, 0, 0))
print(squares)
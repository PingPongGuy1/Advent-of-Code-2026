#| takes 2 microseconds to print.
#- takes 3 microseconds to print.
#F takes 5 microseconds to print.
#7 takes 7 microseconds to print.
#L takes 11 microseconds to print.
#J takes 13 microseconds to print.

old_board = []
while True:
    t = input()
    if t == "":
        break
    old_board.append(t)

# Replace the walls with obstruction to make it easier to detect
board = []
for row in old_board:
    board.append(list("#" + row + "#"))
board.insert(0, list("#" * len(board[0])))
board.append(list("#" * len(board[0])))

print(board)

changed = True
while changed:
    changed = False
    for r in range(1, len(board)-1):#boardheight
        for c in range(1, len(board[0])-1):#boardwidth
            if board[r][c] != ".":
                continue #if it's already set, move on

            # Check which neighbours are obstacles
            obs_up = board[r - 1][c] in {"#", "J", "L", "-"}
            obs_down = board[r + 1][c] in {"#", "-", "7", "F"}
            obs_left = board[r][c - 1] in {"#", "|", "7", "J"}
            obs_right = board[r][c + 1] in {"#", "|", "F", "L"}
            obs_count = int(obs_up) + int(obs_down) + int(obs_left) + int(obs_right)
            if obs_count == 2:
                if obs_up and obs_left:
                    board[r][c] = "F"
                    changed = True
                elif obs_up and obs_right:
                    board[r][c] = "7"
                    changed = True
                elif obs_down and obs_left:
                    board[r][c] = "L"
                    changed = True
                elif obs_down and obs_right:
                    board[r][c] = "J"
                    changed = True
                # never place a | or - in this case
            
            # there's only a few ways you can connect in one direction
            # if you are looking up, the connection has to go downwards
            # meaning it can only be F, 7, or |
            con_up = board[r-1][c] in {"F", "7", "|"}
            con_down = board[r+1][c] in {"J", "L", "|"}
            con_left = board[r][c-1] in {"F", "L", "-"}
            con_right = board[r][c+1] in {"J", "7", "-"}
            con_count = int(con_up) + int(con_down) + int(con_left) + int(con_right)
            if con_count == 2:
                if con_up and con_down:
                    board[r][c] = "|"
                    changed = True
                elif con_left and con_right:
                    board[r][c] = "-"
                    changed = True
                elif con_up and con_left:
                    board[r][c] = "J"
                    changed = True
                elif con_up and con_right:
                    board[r][c] = "L"
                    changed = True
                elif con_down and con_left:
                    board[r][c] = "7"
                    changed = True
                elif con_down and con_right:
                    board[r][c] = "F"
                    changed = True

for row in board:
    print(row)
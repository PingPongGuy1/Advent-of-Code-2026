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
                elif obs_up and obs_down:
                    board[r][c] = "-"
                    changed = True
                elif obs_left and obs_right:
                    board[r][c] = "|"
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

            if obs_count == 2 and con_count == 1:
                # if two walls are blocked and there's one connector,
                # go through the "escape route"
                if con_up:
                    if not obs_down:
                        board[r][c] = "|"
                        changed = True
                    elif not obs_right:
                        board[r][c] = "L"
                        changed = True
                    elif not obs_left:
                        board[r][c] = "J"
                        changed = True
                elif con_down:
                    if not obs_up:
                        board[r][c] = "|"
                        changed = True
                    elif not obs_right:
                        board[r][c] = "F"
                        changed = True
                    elif not obs_left:
                        board[r][c] = "7"
                        changed = True
                elif con_left:
                    if not obs_right:
                        board[r][c] = "-"
                        changed = True
                    elif not obs_down:
                        board[r][c] = "7"
                        changed = True
                    elif not obs_up:
                        board[r][c] = "J"
                        changed = True
                elif con_right:
                    if not obs_left:
                        board[r][c] = "-"
                        changed = True
                    elif not obs_down:
                        board[r][c] = "F"
                        changed = True
                    elif not obs_up:
                        board[r][c] = "L"
                        changed = True

# Calculate microseconds
COST = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}
microseconds = 0
for r in range(1, len(board)-1):
    for c in range(1, len(board[0])-1):
        if board[r][c] not in {"#", "."}:
            microseconds += (COST[board[r][c]] * (1 + (r - 1) + 1000 * (c - 1)))
print(microseconds)
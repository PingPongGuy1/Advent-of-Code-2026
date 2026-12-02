from collections import Counter

ls = input()
counts = Counter(ls)

COLORS = "roygbv"

pos = 0
steps = 0

# part 1
for i in ls:
    destination = COLORS.index(i)
    steps += (destination - pos) % 6
    if pos == destination:
        steps += 6
    pos = destination

print(steps)

# part 2
pos = 0
steps = 0
for _ in range(len(ls)):
    for i in range(6):
        destination = (pos - i) % 6
        if counts[COLORS[destination]] >= 1:
            # subtract
            counts[COLORS[destination]] -= 1
            # add steps
            steps += (destination - pos) % 6
            if pos == destination:
                steps += 6
            # move
            pos = destination
            break
print(steps)
from collections import Counter

ls = input()
counts = Counter(ls)

lookup = {}
lookup["r"] = 0
lookup["o"] = 1
lookup["y"] = 2
lookup["g"] = 3
lookup["b"] = 4
lookup["v"] = 5

lookup[0] = "r"
lookup[1] = "o"
lookup[2] = "y"
lookup[3] = "g"
lookup[4] = "b"
lookup[5] = "v"

pos = 0
steps = 0

# part 1
for i in ls:
    destination = lookup[i]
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
        j = (pos - i) % 6
        if counts[lookup[j]] >= 1:
            counts[lookup[j]] -= 1
            steps += (j - pos) % 6
            if pos == j:
                steps += 6
            pos = j
            break
print(steps)
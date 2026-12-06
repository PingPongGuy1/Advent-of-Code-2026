from math import sqrt
lookup = {}

# find all the connections
while True:
    t = input()
    if t == "":
        break
    base, rest = t.split("-")
    base = int(base)
    connections = set(map(int, rest.split(",")))
    lookup.setdefault(base, set()).update(connections)
    for connection in connections:
        lookup.setdefault(connection, set()).add(base)

# find the first corner
corner = 0
for i in range(len(lookup)):
    if len(lookup[i+1]) == 2:
        corner = i+1
        break

# climb to the middle
a, b = lookup[corner]
c = corner
for i in range(1, int(sqrt(len(lookup)))):
    if i % 2 == 1:
        # find c
        in_common = lookup[a] & lookup[b]
        (c,) = in_common - {c}
    elif i % 2 == 0:
        # find a & b
        a, b = lookup[c] - {a, b}

print(c)
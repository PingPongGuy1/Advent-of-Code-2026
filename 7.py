lookup = {}

while True:
    t = input()
    if t == "":
        break
    parts = t.split()
    lookup[parts[0]] = t

def get_coords(name):
    cmd = lookup[name]
    parts = cmd.split()
    if "is at" in cmd:
        # You know the position, simply return it
        x, y = parts[3].split(",")
        return int(x), int(y)
    elif "is between" in cmd:
        # Find the in between
        loc1 = parts[3]
        loc2 = parts[5]
        x1, y1 = get_coords(loc1)
        x2, y2 = get_coords(loc2)
        return (x1 + x2) // 2, (y1 + y2) // 2
    else:
        # Offset
        x, y = get_coords(parts[4])
        xo, yo = parts[2].split(",")
        return x + int(xo), y + int(yo)

print(get_coords("SHOVEL"))
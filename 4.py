from itertools import product

barcodes = []

while True:
    t = input()
    if t == "":
        break
    barcodes.append(t)

def check(combination, barcode):
    if len(combination) > len(barcode):
        return False
    for i in range(len(barcode)):
        if (combination[i % len(combination)]) != barcode[i] and barcode[i] != "?":
            return False
    return True

steps = 0
for barcode in barcodes:
    pool = set(barcode)
    pool.discard("?")
    const = ""
    
    # base case
    if not pool or len(pool) == 1:
        steps += 1
        continue

    # find the constant
    exit = False
    for letter in barcode:
        if letter != "?" and set(const) != pool:
            const += letter
            if check(const, barcode):
                steps += len(const)
                exit = True
                break
        else:
            if const and check(const, barcode):
                steps += len(const)
                exit = True
            break
    if exit: continue

    # bruteforce search
    for i in range(len(barcode) - len(const)):
        combinations = product(pool, repeat=i+1)
        for combination in combinations:
            ls = const + "".join(combination)
            if check(ls, barcode):
                steps += len(ls)
                exit = True
                break
        if exit: break

print(steps)
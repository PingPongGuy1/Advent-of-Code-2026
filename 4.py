barcodes = []

while True:
    t = input()
    if t == "":
        break
    barcodes.append(t)

def check(combination, barcode):
    ls = ""
    if len(ls) > len(barcode):
        return False
    for i in range(len(barcode)):
        ls += (combination[i % len(combination)])
        if ls[i] != barcode[i] and barcode[i] != "?":
            ###print(combination, barcode, ls, False)
            return False
    ###print(combination, barcode, ls, True)
    return True

# longest one is 8
steps = 0
for barcode in barcodes:
    ls = ""
    pool = set(barcode)
    pool.discard("?")
    const = ""
    exit = False
    # base case
    if not pool or len(pool) == 1:
        steps += 1
        exit = True

    if exit: continue
        
    
    exit = False
    for letter in barcode:
        if letter != "?" and set(const) != pool:
            const += letter
            if check(const, barcode):
                steps += len(const)
                exit = True
                print(const, barcode)
                break
        else:
            if const and check(const, barcode):
                steps += len(const)
                exit = True
            break

    if exit: continue

    for l1 in pool:
        ls = const + l1
        if check(ls, barcode):
            #print(ls)
            steps += len(ls)
            exit = True
            break

    if exit: continue

    exit = False
    for l1 in pool:
        if exit: break
        for l2 in pool:
            if exit: break
            ls = const + l1 + l2
            if check(ls, barcode):
                #print(ls)
                steps += len(ls)
                exit = True
                break
    if exit: continue

    for l1 in pool:
        if exit: break
        for l2 in pool:
            if exit: break
            for l3 in pool:
                if exit: break
                ls = const + l1 + l2 + l3
                if check(ls, barcode):
                    #print(ls)
                    steps += len(ls)
                    exit = True
                    break

    if exit: continue

    exit = False
    for l1 in pool:
        if exit: break
        for l2 in pool:
            if exit: break
            for l3 in pool:
                if exit: break
                for l4 in pool:
                    if exit: break
                    ls = const + l1 + l2 + l3 + l4
                    if check(ls, barcode):
                        #print(ls)
                        steps += len(ls)
                        exit = True
                        break
    if exit: continue

    exit = False
    for l1 in pool:
        if exit: break
        for l2 in pool:
            if exit: break
            for l3 in pool:
                if exit: break
                for l4 in pool:
                    if exit: break
                    for l5 in pool:
                        if exit: break
                        ls = const + l1 + l2 + l3 + l4 + l5
                        if check(ls, barcode):
                            #print(ls)
                            steps += len(ls)
                            exit = True
                            break

    if exit: continue

    exit = False
    for l1 in pool:
        if exit: break
        for l2 in pool:
            if exit: break
            for l3 in pool:
                if exit: break
                for l4 in pool:
                    if exit: break
                    for l5 in pool:
                        if exit: break
                        for l6 in pool:
                            if exit: break
                            ls = const + l1 + l2 + l3 + l4 + l5 + l6
                            if check(ls, barcode):
                                #print(ls)
                                steps += len(ls)
                                exit = True
                                break

    if exit: continue

    exit = False
    for l1 in pool:
        if exit: break
        for l2 in pool:
            if exit: break
            for l3 in pool:
                if exit: break
                for l4 in pool:
                    if exit: break
                    for l5 in pool:
                        if exit: break
                        for l6 in pool:
                            if exit: break
                            for l7 in pool:
                                if exit: break
                                ls = const + l1 + l2 + l3 + l4 + l5 + l6 + l7
                                if check(ls, barcode):
                                    #print(ls)
                                    steps += len(ls)
                                    exit = True
                                    break

    if exit: continue
    exit = False

    for l1 in pool:
        if exit: break
        for l2 in pool:
            if exit: break
            for l3 in pool:
                if exit: break
                for l4 in pool:
                    if exit: break
                    for l5 in pool:
                        if exit: break
                        for l6 in pool:
                            if exit: break
                            for l7 in pool:
                                if exit: break
                                for l8 in pool:
                                    if exit: break
                                    ls = const + l1 + l2 + l3 + l4 + l5 + l6 + l7 + l8
                                    if check(ls, barcode):
                                        #print(ls)
                                        steps += len(ls)
                                        exit = True
                                        break
    if exit: continue
    exit = False

    steps += len(ls)



print(steps)
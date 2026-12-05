from itertools import product

def calculate(op, value, a=None, b=None):
    if op == "add":
        new_val = value * 10 + a
        if new_val >= 10000: return value
        else: return new_val
    elif op == "mult":
        new_val = value * a
        if new_val >= 10000: return value
        else: return new_val
    elif op == "div":
        return value // a
    elif op == "replace":
        return int(str(value).replace(str(a), str(b)))
    elif op == "oct":
        new_val = int(oct(value)[2:])
        if new_val >= 10000: return value
        else: return new_val
    elif op == "bksp":
        return value // 10

def convert(button, value):
    # takes a button and a value and turns it into stuff the calculate() function can use
    button = button.replace("[", "")
    button = button.replace("]", "")
    if "*" in button:
        button = button.replace("*", "")
        return calculate("mult", value, a=int(button))
    elif "/" in button:
        button = button.replace("/", "")
        return calculate("div", value, a=int(button))
    elif "->" in button:
        a, b = button.split("->")
        return calculate("replace", value, a=int(a), b=int(b))
    elif "oct" in button:
        return calculate("oct", value)
    elif "bksp" in button:
        return calculate("bksp", value)
    else:
        return calculate("add", value, a=int(button))

buttons = input().split(" ")
unique_nums = set()
for i in range(3):
    combinations = product(buttons, repeat=i+1)
    for combination in combinations:
        value = 0
        for button in combination:
            value = convert(button, value)
        unique_nums.add(value)
print(sum(unique_nums))

#print(unique_nums)
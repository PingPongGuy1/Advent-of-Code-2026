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

current_set = {0}
next_set = set()
total_set = {0}
while True:
    for value in current_set:
        for button in buttons:
            result = convert(button, value)
            if result not in total_set:
                next_set.add(result)
            total_set.add(result)
    current_set = next_set
    if not next_set:
        break
    next_set = set()

print(sum(total_set))
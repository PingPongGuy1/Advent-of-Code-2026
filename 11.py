acc = 2026
# check for if statements
# only do the function if the if statement is done
def convert(cmd):
    parts = cmd.split()
    if len(parts) == 9:
        # means its an if statement
        if "<" in cmd and acc >= int(parts[-1]):
            return acc
        elif ">" in cmd and acc <= int(parts[-1]):
            return acc
    if "acc +" in cmd:
        return acc + int(parts[4])
    elif "- acc" in cmd:
        return int(parts[2]) - acc

while True:
    t = input()
    if t == "":
        break
    acc = convert(t)

print(acc)
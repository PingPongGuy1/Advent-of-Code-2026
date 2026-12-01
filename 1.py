from collections import Counter

ls = []
while True:
    t = input()
    if t == "":
        break
    ls.append(t)

counts = Counter(ls)

(first, _), (second, _), (third, _) = counts.most_common(3)

print(int(first) * int(second) * int(third))
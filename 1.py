from collections import Counter

ls = []
while True:
    t = input()
    if t == "":
        break
    ls.append(t)

counts = Counter(ls)

(first, _), (second, _), (third, _) = counts.most_common(3)
(last, _), (second_last, _), (third_last, _) = counts.most_common()[:-4:-1]

print(int(first) * int(second) * int(third))
print(int(last) * int(second_last) * int(third_last))
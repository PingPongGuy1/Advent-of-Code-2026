seed = input()
start = int(input())
length = int(input())

target_len = start + length - 1

for i in range(99999999999999):
    if len(seed) >= target_len:
        break
    chunk = seed[i:i + i + 1]
    seed += chunk[::-1]

password = seed[start - 1 : target_len]
print(password)
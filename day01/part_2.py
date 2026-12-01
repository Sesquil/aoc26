with open("input.txt", "r") as f:
    lines = f.readlines()

ids = list(map(int, lines))

count = {}
for i in ids:
    count[i] = count.setdefault(i, 0) + 1

freqs = list(count.items())
freqs.sort(key=lambda p: p[1])
items = freqs[0:3]

res = items[0][0] * items[1][0] * items[2][0]
print(res)

from collections import Counter

with open("input.txt", "r") as f:
    lines = f.readlines()

ids = list(map(int, lines))

count = Counter(ids)
items = count.most_common(3)

"""
count = {}
for i in ids:
    count[i] = count.setdefault(i, 0) + 1

freqs = list(count.items())
freqs.sort(key=lambda p: p[1], reverse=True)
items = freqs[0:3]
"""

res = items[0][0] * items[1][0] * items[2][0]
print(res)

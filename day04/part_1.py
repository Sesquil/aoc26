import math

with open("input.txt", "r") as f:
    lines = f.read().split()

results = []
for line in lines:
    result = len(line)
    for l in range(1, len(line)):
        p = [c for c in line[:l]]
        failed = False
        i = l
        while i < len(line) and not failed:
            for j in range(min(l, len(line)-i)):
                if p[j] == "?":
                    p[j] = line[i]
                elif p[j] != line[i] and line[i] != "?":
                    failed = True
                    break
                i += 1
        if not failed:
            result = l
            break
    results.append(result)

print(sum(results))

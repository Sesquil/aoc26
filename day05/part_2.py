import itertools

with open("input.txt", "r") as f:
    buttons = f.read().split()

buttons = [b[1:-1] for b in buttons]
results = set()
todo = [0]
while todo:
    res = todo.pop()
    for b in buttons:
        if b.isdecimal():
            next_res = 10*res + int(b)
        elif b[0] == "*":
            next_res = res * int(b[1:])
        elif b[0] == "/":
            next_res = res // int(b[1:])
        elif b[1] == "-":
            next_res = int(str(res).replace(b[0], b[3]))
        elif b == "oct":
            next_res = int(oct(res)[2:])
        elif b == "bksp":
            next_res = res // 10
        else:
            next_res = res
        if next_res > 0 and next_res <= 9999 and not next_res in results:
            results.add(next_res)
            todo.append(next_res)

print(sum(results))

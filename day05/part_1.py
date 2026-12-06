import itertools

with open("input.txt", "r") as f:
    buttons = f.read().split()

max_len = 3
buttons = [b[1:-1] for b in buttons]
results = set()
for l in range(1, max_len+1):
    for button_subset in itertools.product(buttons, repeat=l):
        res = 0
        for b in button_subset:
            if b.isdecimal():
                res = 10*res + int(b)
            elif b[0] == "*":
                res *= int(b[1:])
            elif b[0] == "/":
                res //= int(b[1:])
            elif b[1] == "-":
                res = int(str(res).replace(b[0], b[3]))
            elif b == "oct":
                res = int(oct(res)[2:])
            elif b == "bksp":
                res //= 10 
        results.add(res)

print(sum(results))

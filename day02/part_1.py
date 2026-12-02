with open("input.txt", "r") as f:
    lines = f.read().split()

way_to_idx = {c: i for i, c in enumerate("roygbv")}

for prog in lines:
    pos = 0
    prog = [way_to_idx[c] for c in prog]
    for cmd in prog:
        dp = cmd - (pos % 6) 
        if dp <= 0: dp += 6
        pos += dp
    print(pos)

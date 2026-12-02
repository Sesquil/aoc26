with open("input.txt", "r") as f:
    lines = f.read().split()

way_to_idx = {c: i for i, c in enumerate("_oygbvr")}

for prog in lines:
    pos = 0
    prog = [way_to_idx[c] for c in prog]
    for idx in range(1, 7):
        pos += 6 * prog.count(idx)
    pos -= max(prog) - min(prog)
    print(pos)

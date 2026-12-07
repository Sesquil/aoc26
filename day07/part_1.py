import numpy as np

with open("input.txt", "r") as f:
    lines = f.readlines()

def add_var(v):
    if not v+"0" in vars and not v+"0" in vals:
        vars[v+"0"] = len(vars)
        vars[v+"1"] = len(vars)

def add_val(v, p):
    if not v+"0" in vals:
        vals[v+"0"] = p[0]
        vals[v+"1"] = p[1]

# read values from equations
vals = {}
for line in lines:
    line = line.split()
    if line[2] == "at":
        pos = tuple(map(float, line[3].split(",")))
        add_val(line[0], pos)

#print(vals)

# read variables from equations
vars = {}
for line in lines:
    line = line.split()
    if line[2] == "between":
        add_var(line[0])
        add_var(line[3])
        add_var(line[5])
    elif line[2] != "at":
        add_var(line[0])
        add_var(line[4])
num_vars = len(vars)

#print(vars)

# build equation system
A = []
b = []
for line in lines:
    line = line.split()
    v = line[0]
    if line[2] == "between":
        u, w = line[3], line[5]
        for i in (0, 1):
            res = 0.0
            row = [0.0]*num_vars
            if v+str(i) in vals:
                res -= vals[v+str(i)]
            else:
                row[vars[v+str(i)]] += 1.0
            if u+str(i) in vals:
                res += 0.5 * vals[u+str(i)]
            else:
                row[vars[u+str(i)]] -= 0.5
            if w+str(i) in vals:
                res += 0.5 * vals[w+str(i)]
            else:
                row[vars[w+str(i)]] -= 0.5
            A.append(row)
            b.append(res)
    elif line[2] != "at":
        u = line[4]
        diff = tuple(map(float, line[2].split(",")))
        for i in (0, 1):
            res = diff[i]
            row = [0.0]*num_vars
            if v+str(i) in vals:
                res -= vals[v+str(i)]
            else:
                row[vars[v+str(i)]] += 1.0
            if u+str(i) in vals:
                res += vals[u+str(i)]
            else:
                row[vars[u+str(i)]] -= 1.0
            A.append(row)
            b.append(res)

#print(len(A), len(A[0]))
#print(len(b))

# solve equation system
A = np.array(A)
b = np.array(b)
x = np.linalg.lstsq(A, b)[0]
print(f'{round(x[vars["SHOVEL0"]])},{round(x[vars["SHOVEL1"]])}')

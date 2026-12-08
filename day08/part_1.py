with open("input.txt", "r") as f:
    lines = f.readlines()

seed = lines[0].split(":")[1].strip()
start = int(lines[1].split(":")[1])
length = int(lines[2].split(":")[1])

n = 1
s = seed
while len(s) < start+length-1:
    s += s[n-1:2*n-1][::-1]
    #print(f"Step {n}: {s}")
    n += 1

password = s[start-1:start+length-1]
print(password)

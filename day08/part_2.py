with open("input.txt", "r") as f:
    lines = f.readlines()

seed = lines[0].split(":")[1].strip()
start = int(lines[1].split(":")[1]) + 100000000000000
length = int(lines[2].split(":")[1])

"""
Define L(n) as len(s) after step n, so we have:
  L(0) = len(seed)
  L(n) = len(seed) + n * (n + 1) / 2 for n > 0
For s[i] with L(n - 1) <= i < L(n) appended at step n we have:
  s[L(n) - 1 - k] = s[n + k - 1] for k = 0, ..., n-1
so we obtain:
  s[i] = s[j] with j = n + L(n) - i - 2
"""

password = ""
for i in range(start-1, start+length-1):
    while i >= len(seed):
        n = int((2 * (i - len(seed)))**0.5)
        len_n = len(seed) + (n*(n+1)) // 2
        if i >= len_n:
            n += 1
            len_n += n
        assert len_n - n <= i and i < len_n
        i = n + len_n - i - 2
    password += seed[i]

print(password)

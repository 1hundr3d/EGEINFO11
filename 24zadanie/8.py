f = open("8.txt").readline()

curr = 1
max_len = 0
i = 1

while i < len(f):
    if (f[i] == "A" and f[i-1] == "B") or (f[i] == "B" and f[i-1] == "A"):
        curr = 1
    else:
        curr += 1
    max_len = max(max_len, curr)
    i += 1
print(max_len)
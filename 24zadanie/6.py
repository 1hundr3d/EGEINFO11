f = open("6.txt").readline()
curr = 0
max_len = 0
i = 0

while i < len(f) - 1:
    if f[i] == "A" and (f[i+1] == "B" or f[i+1] == "D"):
        curr += 1
        i += 2
        max_len = max(curr, max_len)
    else:
        i += 1
        curr = 0
print(max_len)
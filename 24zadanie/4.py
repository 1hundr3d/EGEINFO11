f = open("4.txt").readline()
curr = 0
max_len = 0
i = 0

while i < len(f) - 1:
    if f[i] == "C" and (f[i+1] == "A" or f[i+1] == "B"):
        curr += 1
        max_len = max(curr, max_len)
        i += 2
    else:
        curr = 0
        i += 1

print(max_len)
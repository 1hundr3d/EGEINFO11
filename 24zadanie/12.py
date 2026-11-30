f = open("12.txt").readline()

curr = 0
best = 0
i = 0
while i < len(f) - 1:
    if f[i] == "A" and (f[i+1] == "B" or f[i+1] == "D"):
        curr += 1
        i += 2
        best = max(curr, best)
    else:
        curr = 0
        i += 1
print(best)
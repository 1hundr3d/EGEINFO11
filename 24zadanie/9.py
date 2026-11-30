f = open("9.txt").readline()

best = curr = pend = 0
pos = -1
for i in range(len(f)):
    if f[i].isdigit():
        if pos >= 0 and f[pos] != "0":
            curr += 1
        else:
            pos = i
            curr = pend + 1 if pend else 1
        best = max(best, curr)
        pend = 0
    else:
        pend = curr + 1 if curr else 0
        curr = 0
        pos = -1
print(best)
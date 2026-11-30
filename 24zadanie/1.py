f = open("1.txt").readline()

curr = 0
best = 0
pend = 0
pos = -1

for i in range(len(f)):
    if f[i].isdigit():
        if pos >= 0 and f[pos] != '0':
            curr += 1
        else:
            pos = i
            curr = pend + 1 if pend else 1
        pend = 0
        best = max(best, curr)
    else:
        pend = curr + 1 if curr else 0
        curr = 0
        pos = -1
print(best)
# -----------------------------------------------

f = open("11.txt").readline()
curr = 0
best = 0
pos = -1
for i in range(len(f) - 1):
    if not (f[i] == "P" and f[i + 1] == "P"):
        curr += 1
        best = max(curr, best)
    else:
        curr = 1
    
print(best)

f = open("10.txt")
k = 0
for s in f:
    a4 = [int(x) for x in s.split()]
    a1 = [x for x in a4 if a4.count(x) == 1]
    amax = max(a4)

    if amax < (sum(a4) - amax) and len(a1) == 4:
        k += 1
print(k)
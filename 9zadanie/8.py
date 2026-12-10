f = open("8.txt")
k = 0
for s in f:
    a7 = [int(x) for x in s.split()]
    amax = max(a7)
    a5 = [x for x in a7 if a7.count(x) == 1]
    a2 = [x for x in a7 if a7.count(x) == 2]

    if len(a2) == 4 and len(a5) == 3 and a7.count(amax) == 1:
        k += 1
print(k)
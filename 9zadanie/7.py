f = open("7.txt")
k = 0
for s in f:
    k += 1
    a = [int(x) for x in s.split()]
    a2 = [x for x in a if a.count(x) == 2]
    a3 = [x for x in a if a.count(x) == 1]

    if len(a2) != 0:
        avg = sum(a2) / len(a2)
    amax = max(a3)

    if len(a2) == 4 and len(a3) == 3 and avg < amax:
        print(k)
        break
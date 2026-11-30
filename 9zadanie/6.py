f = open("6.txt")
k = 0
for s in f:
    k += 1
    a = [int(x) for x in s.split()]
    a4 = [x for x in a if a.count(x) == 1]
    amax = max([x for x in a])
    amin = min([x for x in a])

    if len(a4) == 5 and ((amax + amin) * 2) > ((sum(a) - amax - amin) * 3):
        print(sum(a))
        break
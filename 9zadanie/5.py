f = open("5.txt")
for s in f:
    a = [int(x) for x in s.split()]
    a3 = [x for x in a if a.count(x) == 3]
    a1 = [x for x in a if a.count(x) == 1]

    if (len(a3) == 3 and len(a1) == 4) and sum([x for x in a1]) / len(a1) <= a3[0]:
        print(sum([x for x in a]))
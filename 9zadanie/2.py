f = open("2.txt")
k = 0
for s in f:
    a = [int(x) for x in s.split()]
    a2 = [x for x in a if a.count(x) == 2 ]
    a1 = [x for x in a if a.count(x) == 1]

    if len(a2) == 4 and a.count(max(a)) == 1:
        k += 1
print(k)
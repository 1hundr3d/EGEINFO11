f = open("9.txt")
k = 0
for s in f:
    a6 = [int(x) for x in s.split()]
    a1 = [x for x in a6 if a6.count(x) == 3]
    a3 = [x for x in a6 if a6.count(x) == 1]
    if (sum(a1))**2 > (sum(a3))**2:
        k += 1
print(k)
    
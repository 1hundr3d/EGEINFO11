f = open("4.txt")
k = 0
for s in f:
    a = [int(x) for x in s.split()]
    a2 = [x for x in a if a.count(x) == 2]
    nepovtor = [x for x in a if a.count(x) == 1]

    if len(a2) == 4 and sum([int(x) for x in set(nepovtor)]) / 3 <= sum([x for x in a]) / len(a):
        k += 1
print(k)
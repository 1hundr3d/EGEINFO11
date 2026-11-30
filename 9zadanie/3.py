f = open("3.txt")

for s in f:
    a = [int(x) for x in s.split()]
    a1 = [x for x in a if a.count(x) == 1]

    if len(a1) == 5 and (2 * (max(a) + min(a))) > (3 * (sum(a) - max(a) - min(a))):
        print(sum([x for x in a]))
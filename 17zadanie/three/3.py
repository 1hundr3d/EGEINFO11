a = [int(x) for x in open("3.txt")]
otv = []
amax = max([x for x in a if x % 100 == 13])

for i in range(len(a) - 2):
    tri = [a[i], a[i+1], a[i+2]]
    da = [x for x in tri if 100 <= x  <= 999]

    if len(da) == 2 and sum(tri) >= amax:
        otv.append(sum(tri))
print(len(otv), max(otv))
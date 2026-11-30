a = [int(x) for x in open("4.txt")]
amax = max([x for x in a if abs(x) % 100 == 17])
otv = []
for i in range(len(a) - 2):
    tri = [a[i], a[i+1], a[i+2]]
    da = [x for x in tri if 100 <= abs(x) <= 999]

    if len(da) >= 1 and sum(tri) > amax:
        otv.append(sum(tri))
print(len(otv), max(otv))
a = [int(x) for x in open("7.txt")]
aman = max([x for x in a if abs(x) % 100 == 27])
otv = []
for i in range(len(a) - 2):
    tri = [a[i], a[i+1], a[i+2]]
    a5 = [x for x in tri if 10000 <= x <= 99999]

    if len(a5) >= 1 and sum(tri) >= aman:
        otv.append(sum(tri))

print(len(otv), max(otv))
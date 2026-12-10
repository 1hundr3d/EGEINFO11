a = [int(x) for x in open("8.txt")]
amin = min([x for x in a if abs(x) % 100 == 15 and 100 <= abs(x) <= 999])
otv = []
for i in range(len(a) - 2):
    tri = [a[i], a[i+1], a[i+2]]
    if all(x > 0 for x in tri) or all(x < 0 for x in tri):
        if min(tri) * max(tri) > amin * amin:
            otv.append(min(tri) * max(tri))
print(len(otv), min(otv))
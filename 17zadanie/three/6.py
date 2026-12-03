a = [int(x) for x in open("6.txt")]
amin = min([x for x in a if 100 <= abs(x) <= 999 and abs(x) % 100 == 15 ])
otv = []

for i in range(len(a) - 2):
    a3 = [a[i], a[i+1], a[i+2]]
    if (all(x > 0 for x in a3) or all(x < 0 for x in a3)) and (min(a3) * max(a3)) > amin**2:
        otv.append(min(a3) * max(a3))
print(len(otv), min(otv))
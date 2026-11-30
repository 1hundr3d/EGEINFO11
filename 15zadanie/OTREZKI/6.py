def f(x, a1, a2):
    P = 10 <= x <= 29
    Q = 13 <= x <= 18
    A = a1 <= x <= a2
    return (A <= P) or Q

ox = []
for i in (10, 29, 13, 18):
    ox += [i-0.1, i, i+0.1]

m = []

for a1 in ox:
    for a2 in ox:
        if a2 > a1:
            if all(f(x, a1, a2)==1 for x in ox):
                m.append(round(a2-a1))
print(max(m))
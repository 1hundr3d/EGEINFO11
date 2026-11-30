def F(x, a1, a2):
    P = 30 <= x <= 65
    Q = 10 <= x <= 35
    A = a1 <= x <= a2
    return (not A) <= (P <= (not Q))

ox = []
for i in (30, 65, 10, 35):
    ox += [i-0.1, i, i+0.1]

m = []
for a1 in ox:
    for a2 in ox:
        if a2 > a1 and all(F(x, a1, a2) == 1 for x in ox):
            m.append(a2-a1)

print(min(m))
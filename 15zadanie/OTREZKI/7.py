def f(x, a1, a2):
    P = 117 <= x <= 158
    Q = 129 <= x <= 180
    A = a1 <= x <= a2
    return P <= ((Q and (not A)) <= (not P))

ox = []
for i in (117, 158, 129, 180):
    ox += [i-0.1, i, i+0.1]

m = []

for a1 in ox:
    for a2 in ox:
        if a2 > a1:
            if all(f(x, a1, a2) == 1 for x in ox):
                m.append(round(a2-a1))
print(min(m))
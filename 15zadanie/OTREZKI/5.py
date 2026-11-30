def f(x, a1, a2):
    P = 17 <= x <= 54
    Q = 37 <= x <= 83
    A = a1 <= x <= a2
    return P <= ((Q and (not A)) <= (not P))

ox = []
for i in(17, 54, 37, 83):
    ox += [i-0.1, i, i+0.1]

m = []

for a1 in ox:
    for a2 in ox:
        if a2 > a1:
            if all(f(x, a1, a2) == 1 for x in ox):
                m.append(round(a2 - a1))
print(min(m))
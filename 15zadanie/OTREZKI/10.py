def f(x, a1, a2):
    D = 17 <= x <= 58
    C = 29 <= x <= 80
    A = a1 <= x <= a2
    return D <= (((not C) and (not A)) <= (not D))
ox = []
for i in (17, 58, 29, 80):
    ox += [i-0.1, i, i+0.1]

m = []
for a1 in ox:
    for a2 in ox:
        if a2 > a1:
            if all(f(x, a1, a2) == 1 for x in ox):
                m.append(round(a2-a1))
print(min(m))
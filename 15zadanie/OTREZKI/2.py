def f(x, a1, a2):
    D = 15 <= x <= 40
    C = 21 <= x <= 63
    A = a1 <= x <= a2
    return D <= (( (not C) and (not A) ) <= (not D) )

ox = []

for i in (15, 40, 21, 63):
    ox += [i-0.1, i, i+0.1]

m = []

for a1 in ox:
    for a2 in ox:
        if a2 > a1 and all(f(x, a1, a2) == 1 for x in ox):
            m.append(round(a2-a1))

print(min(m))
def f(x, a1, a2):
    B = 32 <= x <= 425
    C = 130 <= x <= 480
    D = 290 <= x <= 575
    A = a1 <= x <= a2
    return (C <= (not(D)) and A) and (not(B))

ox = []
for i in (32, 425, 130, 480, 290, 575):
    ox += [i-0.1, i, i+0.1]
m = []

for a1 in ox:
    for a2 in ox:
        if a2 > a1:
            if all(f(x, a1, a2) == 0 for x in ox):
                m.append(round(a2-a1))
print(max(m))

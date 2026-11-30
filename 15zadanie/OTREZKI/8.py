def f(x, a1, a2):
    B = 115 <= x <= 140
    C = 121 <= x <= 163
    A = a1 <= x <= a2
    return ( not(B) ) <= ( ( C and not(A) ) <= B )

ox = []
for i in (115, 140, 121, 163):
    ox += [i-0.1, i, i+0.1]
m = []
for a1 in ox:
    for a2 in ox:
        if a2 > a1:
            if all(f(x, a1, a2) == 1 for x in ox):
                m.append(round(a2-a1))
print(min(m))
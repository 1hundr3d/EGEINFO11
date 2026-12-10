from functools import lru_cache

@lru_cache(None)
def F(n):
    if n >= 19:
        return F(n-4) + 3580
    if n < 19:
        return 6 * (G(n-7) - 36)

def G(n):
    steps = 0
    while n < 248045:
        n += 9
        steps += 1
    return n / 20 + 28 - (4 * steps)

for n in range(1, 677):
    F(n)

print(F(673))
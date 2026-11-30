from functools import lru_cache

@lru_cache(None)
def F(n):
    if n >= 20:
        return F(n-5) + 3219
    else:
        return 8 * (G(n-9) - 34)

def G(n):
    steps = 0
    while n < 250000:
        n += 9
        steps += 1
    return n / 24 + 32 - (steps * 3)

for n in range(1, 930):
    F(n)

print(F(925))
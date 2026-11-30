from functools import lru_cache

@lru_cache(None)
def F(n):
    return 3 * G(n - 3) + 7

def G(n):
    steps = 0
    while n > 20:
        n -= 3
        steps += 1
    return n + 2 + steps

for n in range(1, 37813):
    F(n)

print(F(37811))
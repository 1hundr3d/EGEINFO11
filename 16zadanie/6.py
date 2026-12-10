from functools import lru_cache

@lru_cache(None)
def F(n):
    if n >= 20:
        return (n-3) * F(n-5)
    if n < 20:
        return n

for n in range(1, 44655):
    F(n)

print( (F(44651) - 350 * F(44646)) / F(44641) )
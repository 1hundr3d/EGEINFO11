from functools import lru_cache

@lru_cache(None)
def F(n):
    if n > 2024:
        return n
    else:
        return n * F(n + 1)
    
for n in range(2030, 0, -1):
    F(n)

print(F(2022) / F(2024))
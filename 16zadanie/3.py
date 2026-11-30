from functools import lru_cache

@lru_cache(None)
def F(n):
    if n <= 3:
        return 1
    else:
        return (n + 3) * F(n-2)

for n in range(1, 2030):
    F(n)

print(F(2028) / F(2024))
    
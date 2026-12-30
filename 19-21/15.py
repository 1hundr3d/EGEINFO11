def first(a, n):
    if a <= 20:
        return n % 2 == 0
    if n == 0:
        return 0
    h = [
        first(a - 2, n - 1),
        first(a - 4, n - 1),
        first(a // 2, n - 1)
    ]
    return any(h) if n % 2 != 0 else all(h)
print("19.", min([s for s in range(21, 210) if not first(s, 1) and first(s, 2)]))
print("19.", [s for s in range(21, 210) if not first(s, 1) and first(s, 3)])
print("20.", min([s for s in range(21, 210) if not first(s, 2) and first(s, 4)]))
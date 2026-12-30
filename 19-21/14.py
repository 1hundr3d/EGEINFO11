def first(a, n):
    if a >= 38:
        return n % 2 == 0
    if n == 0:
        return 0
    h = [
        first(a + 1, n - 1),
        first(a * 2, n - 1)
    ]
    return any(h) if n % 2 != 0 else all(h)

print("19.", min([s for s in range(1, 38) if not first(s, 1) and first(s, 2)]))
print("20.", [s for s in range(1, 38) if not first(s, 1) and first(s, 3)])
print("21.", min([s for s in range(1, 38) if not first(s, 2) and first(s, 4)]))
def first(a, b, n):
    if (a + b) >= 154:
        return n % 2 == 0
    if n == 0:
        return 0
    h = [
        first(a + 3, b, n - 1),
        first(a * 3, b, n - 1),
        first(a, b + 3, n - 1),
        first(a, b * 3, n - 1)
    ]
    return any(h)
print("19.", min([s for s in range(1, 143) if first(13, s, 2)]))
def second(a, b, n):
    if (a + b) >= 154:
        return n % 2 == 0
    if n == 0:
        return 0
    h = [
        second(a + 3, b, n - 1),
        second(a * 3, b, n - 1),
        second(a, b + 3, n - 1),
        second(a, b * 3, n - 1)
    ]
    return any(h) if n % 2 != 0 else all(h)
print("20.", [s for s in range(1, 143) if not second(13, s, 1) and second(13, s, 3)])
print("21.", min([s for s in range(1, 143) if not second(13, s, 2) and second(13, s, 4)]))
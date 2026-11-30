def first(a, b, n):
    if (a + b) >= 49:
        return n % 2 == 0
    if n == 0:
        return 0

    h = [
        first(a + 1, b, n - 1),
        first(a * 3, b, n - 1),
        first(a, b + 1, n - 1),
        first(a, b * 3, n - 1)
    ]
    return any(h)
print("#19", min([s for s in range(1, 44) if first(5, s, 2)]))

def second(a, b, n):
    if (a + b) >= 49:
        return n % 2 == 0
    if n == 0:
        return 0

    h = [
        second(a + 1, b, n - 1),
        second(a * 3, b, n - 1),
        second(a, b + 1, n - 1),
        second(a, b * 3, n - 1)
    ]
    return any(h) if n % 2 != 0 else all(h)
print("#20", [s for s in range(1, 44) if not second(5, s, 1) and second(5, s, 3)])
print("#21", min([s for s in range(1, 44) if not second(5, s, 2) and second(5, s, 4)]))
def F(start, end):
    if start > end or start == 20:
        return 0
    if start == end:
        return 1
    if start < end:
        return F(start + 1, end) + F(start + 2, end) + F(start * 3, end)

print(F(4, 10) * F(10, 22))
def F(start, end):
    if start < end:
        return 0
    if start == end:
        return 1
    if start > end:
        return F(start - 1, end) + F(start // 2, end)

print(F(30, 12) * F(12, 1))
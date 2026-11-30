def F(start, end):
    if start > end or start == 25:
        return 0
    if start == end:
        return 1
    if start < end:
        return F(start + 1, end) + F(start * 2, end)

print(F(2, 14) * F(14, 29))
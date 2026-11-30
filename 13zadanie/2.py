def F(start, end):
    if start > end or start == 13:
        return 0
    if start == end:
        return 1
    if start < end:
        return F(start + 1, end) + F(start + 2, end) + F(start * 3, end)

print(F(3, 8) * F(8, 18))
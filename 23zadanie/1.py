def F(start, end):
    if start > end or start == 35:
        return 0
    if start == end:
        return 1
    if start < end:
        return F(start + 1, end) + F(start + 2, end) + F(start * 2, end)


print(F(7, 13) * F(13, 15) * F(15, 51))

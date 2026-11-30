def F(start, end):
    if start > end:
        return 0
    if start == end:
        return 1
    if start < end:
        ways = 0
        ways += F(start + 1, end)
        ways += F(start + 10, end)
        return ways

print(F(25, 48))
def F(start, end):
    if start > end:
        return 0
    if start == end:
        return 1
    if start < end:
        ways = 0
        ways += F(start + 1, end)
        if str(start).count("1") > 0:
            num = str(start)
            num = num.replace("1", "3")
            ways += F(int(num), end)
    return ways

print(F(12, 32) * F(32, 74))
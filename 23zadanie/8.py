def F(start, end):
    if start > end:
        return 0
    if start == end:
        return 1
    if start < end:
        ways = 0
        ways += F(start + 1, end)
        des = (start // 10) % 10
        edin = start % 10
        if des < edin:
            num = str(start)
            num = f"{num[:-2]}{edin}{des}"
            num = int(num)
            ways += F(num, end)
    return ways
print(F(101, 123) * F(123, 146))
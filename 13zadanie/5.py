def F(start, end):
    ways = 0
    if start > end:
        return 0
    if start == end:
        return 1
    if start < end:
        ways += F(start + 1, end)
        edin = start % 10
        des = start // 10 % 10
        s = str(start)
        if des < edin:
            number = f"{s[:-2]}{edin}{des}"
            num = int(number)
            ways += F(num, end)
    return ways

print(F(100, 141))
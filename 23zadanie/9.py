def F(start, end):
    if start > end:
        return 0
    if start == end:
        return 1
    if start < end:
        ways = 0
        ways += F(start + 1, end)
        edin = start % 10
        des = (start // 10) % 10
        if edin > des:
            num = f"{str(start)[:-2]}{edin}{des}"
            num = int(num)
            ways += F(num, end)
    return ways

print(F(100, 143))
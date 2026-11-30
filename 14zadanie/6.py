def F(n):
    if n == 0:
        return "0"
    binary = ""
    while n > 0:
        binary = str(n % 7) + binary
        n = n // 7
    return binary

for x in range(1, 2031):
    a = 7**170 + 7**100 - x
    n  = F(a)
    if n.count("0") == 71:
        print(x)

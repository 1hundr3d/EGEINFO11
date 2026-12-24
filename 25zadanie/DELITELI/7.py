def divs(x):
    d = set()
    for i in range(2, int(x**0.5) + 1):
        if x % i == 0:
            d.add(i)
            d.add(x // i)
    return d

x = 700_000
k = 0
while k < 5:
    x += 1
    dels = divs(x)
    dels = list(dels)
    if dels:
        M = max(dels) + min(dels)
    else:
        M = 0
    if M % 10 == 8:
        k += 1
        print(x, M)
        
def divs(x):
    d = set()
    for i in range(2, int(x**0.5) + 1):
        if x % i == 0:
            if is_prime(i):
                d.add(i)
            if is_prime(x // i):
                d.add(x // i)
    return d

def is_prime(x):
    return x > 1 and all( x % i != 0 for i in range(2, int(x**0.5) + 1))

x = 7_800_000
k = 0
while k < 5:
    x += 1
    div = divs(x)
    div = set(div)
    if div:
        M = max(div) + min(div)
    else:
        M = 0
    if M % 100 == 63 and M % (len(div)) == 0:
        print(x, M)
        k += 1
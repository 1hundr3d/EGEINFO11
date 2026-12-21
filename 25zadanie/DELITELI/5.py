def divs(x):
    d = set()
    for i in range(2, int(x**0.5) + 1):
        if x % i == 0:
            if prime(i):
                d.add(i)
            if prime(x // i):
                d.add(x // i)
    return d

def prime(x):
    return x > 1 and all(x % i != 0 for i in range(2, int(x**0.5) + 1))
k = 0
for x in range(13_200_000 + 1, 14_000_000):
    d = divs(x)
    if d:
        M = max(d) + min(d)
    else:
        M = 0
    if M > 30_000 and M % 100 == 55:
        print(x, M)
        k += 1
        if k == 5:
            break
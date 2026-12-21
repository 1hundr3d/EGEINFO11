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
for x in range(11_780_293_335, 13_000_000_000):
    d = divs(x)
    if d:
        M = max(d) + min(d)
    else:
        M = 0
    if M > 85_000 and prime(M) == True and str(M).count("67") == 1:
        print(x, M)
        k += 1
        if k == 5:
            break
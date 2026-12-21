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
for x in range(8_004_389_828 + 1, 9_000_000_000, 2):
    d = sorted(divs(x))
    if d and len(d) > 1:
        M = d[-1] + d[-2]
    else:
        M = 0
    if M > 70_000 and prime(M) == True and str(M).count("45") == 1:
        print(M)
        k += 1
        if k == 5:
            break

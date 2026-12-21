def divs(x):
    d = set()
    for i in range(2, int(x**0.5) + 1):
        if x % i == 0:
            if prime(i) == True:
                d.add(i)
            if prime(x // i) == True:
                d.add(x // i)
    return d

def prime(x):
    return x > 1 and all(x % i != 0 for i in range(2, int(x**0.5) + 1))

k = 0
x = 1103285717
while k < 5:
    x += 1
    d = divs(x)
    d = list(d)
    if len(d) == 2 and d[0] * d[1] == x and str(d[0]).count("16") == 1 and str(d[1]).count("16") == 1:
        print(x, min(d))
        k += 1
    if len(d) == 1 and d[0]**2 == x and str(d[0]).count("16") == 1:
        print(x, min(d))
        k += 1

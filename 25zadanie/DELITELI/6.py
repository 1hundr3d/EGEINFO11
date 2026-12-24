def divs(x):
    d = set()
    for i in range(2, int(x**0.5) + 1):
        if x % i == 0:
            if is_prime(i) == True:
                d.add(i)
            if is_prime(x // i) == True:
                d.add(x // i)
    return d

def is_prime(x):
    return x > 1 and all(x % i != 0 for i in range(2, int(x**0.5) + 1))

x = 5_100_000 
k = 0
while k < 5:
    x += 1
    dels = divs(x)
    dels = list(dels)
    if dels:
        M = max(dels) + min(dels)
    else:
        M = 0
    if M > 50_000 and str(M) == str(M)[::-1]:
        k += 1
        print(x, M)
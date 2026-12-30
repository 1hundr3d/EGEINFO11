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
    return x > 1 and all(x % i != 0 for i in range(2, int(x**0.5) + 1))

x = 1_475_000
k = 0
while k < 5:
    x -= 1
    div = divs(x)
    div = list(div)
    if div:
        S = sum(div)
    else:
        S = 0
    if S != 0 and S <= 42_000 and S % 6 == 0:
        print(x, S)
        k += 1
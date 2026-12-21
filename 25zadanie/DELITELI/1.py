def dels(n):
    delss = set()
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            delss.add(i)
            delss.add(n // i)
    return delss
k = 0
for x in range(800_000, 1_000_000):
    dels1 = dels(x)
    dels9 = [x for x in dels1 if x % 10 == 9 and x != 9]
    if dels9:
        print(x, min(dels9))
        k += 1
        if k == 5:
            break

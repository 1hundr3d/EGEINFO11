# Задание 7
otv = []
for N in range(1, 1000):
    R = bin(N)[2:]
    sumbin = sum([int(x, 2) for x in R])
    if sumbin % 2 == 0:
        R = f"10{R[2:]}0"
    else:
        R = f"11{R[2:]}1"
    R = int(R, 2)
    if R > 40:
        print(N)
        break
    
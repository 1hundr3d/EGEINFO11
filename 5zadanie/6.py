# Задание 6
otv = []
for N in range(1, 1000):
    R = bin(N)[2:]
    if N % 3 == 0:
        R = f"{R}{R[-3:]}"
    else:
        ost = bin((N % 3) * 3)[2:]
        R = f"{R}{ost}"
    R = int(R, 2)
    if R <= 208:
        otv.append(R)
print(max(otv))
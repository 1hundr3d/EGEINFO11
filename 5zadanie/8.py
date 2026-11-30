# Задание 8
def F(N):
    if N == 0:
        return "0"
    binary = ""
    while N > 0:
        binary = str(N % 3) + binary
        N = N // 3
    return binary

otv = []

for N in range(1, 1000):
    R = F(N)
    if N % 3 == 0:
        R = f"{R}{R[-2:]}"
    else:
        ost = F((N % 3) * 5)
        R = f"{R}{ost}"
    R = int(R, 3)
    if R > 133:
        otv.append(R)
print(min(otv))
        
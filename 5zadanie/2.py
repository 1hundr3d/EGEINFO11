# Задание 2
def F(N):
    if N == 0:
        return "0"
    binary = ""
    while N > 0:
        binary = str(N % 2) + binary
        N = N // 2
    return binary

for N in range(1, 1000):
    R = F(N)
    if N % 3 == 0:
        R = f"{R}{R[-3:]}"
    else:
        ost = (N % 3) * 3
        ost = F(ost)
        R = f"{R}{ost}"
    R = int(R, 2)
    if R >= 200:
        print(N)
        break

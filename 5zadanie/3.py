# Задание 3
def F(N):
    if N == 0:
        return "0"
    binary = ""
    while N > 0:
        binary = str(N%2) + binary
        N = N // 2
    return binary

for N in range(1, 1000):
    R = F(N)
    if sum(int(x) for x in R) % 2 == 0:
        R = f"10{R[2:]}0"
    else:
        R = f"11{R[2:]}1"
    R = int(R, 2)
    if R >= 60:
        print(N)
        break
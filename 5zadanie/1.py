# Задание 1
def F(N):
    if N == 0:
        return "0"
    binary = ""
    while N > 0:
        binary = str(N % 2) + binary
        N = N // 2
    return binary
otv = []
for N in range(1, 1000):
    R = F(N)
    if N % 2 == 0:
        R = f"10{R}"
    else:
        R = f"1{R}01"

    R = int(R, 2)
    if R > 441:
        otv.append(N)
print(min(otv))
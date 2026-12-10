otv = []
for N in range(1, 1000):
    R = bin(N)[2:]
    if N % 2 != 0:
        R = f"{R}01"
    else:
        R = f"{R}10"
    R = int(R, 2)
    if R < 109:
        otv.append(R)
print(max(otv))
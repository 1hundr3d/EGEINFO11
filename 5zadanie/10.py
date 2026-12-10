otv = []
for N in range(1, 1000):
    R = bin(N)[2:]
    if N % 2 == 0:
        R = f"{R}00"
    else:
        R = f"{R}11"
    R = int(R, 2)
    if R < 102:
        otv.append(N)
print(max(otv))
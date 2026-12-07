f = [int(x) for x in open("9.txt")]
otv = []
amin = min([x for x in f if 10 <= x <= 99])
for i in range(len(f) - 1):
    pare = [f[i], f[i+1]]
    if ((10 <= pare[0] <= 99 and not(10 <= pare[1] <= 99)) or (10 <= pare[1] <= 99 and not(10 <= pare[0] <= 99))) and sum(pare) % amin == 0:
        otv.append(sum(pare))
print(len(otv), max(otv))
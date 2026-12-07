f = [int(x) for x in open("8.txt")]
otv = []
break32 = [x for x in f if abs(x) % 32 == 0]
count32 = len(break32)

for i in range(len(f) - 1):
    pare = [f[i], f[i+1]]

    if (pare[0] < 0 or pare[1] < 0) and sum(pare) < count32:
        otv.append(sum(pare))
print(len(otv), max(otv))
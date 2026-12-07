f = [int(x) for x in open("7.txt")]
otv = []
amin = min([x for x in f])

for i in range(len(f) - 1):
    pare = [f[i], f[i+1]]

    if pare[0] % 20 == amin or pare[1] % 20 == amin:
        otv.append(sum(pare))
print(len(otv), max(otv))
a = [int(x) for x in open("1.txt")]
otv = []
for i in range(len(a) - 1):
    minimal = min(a)
    if (a[i] % 29 == minimal) or (a[i+1] % 29 == minimal):
        otv.append(a[i] + a[i+1])
print(len(otv), max(otv))
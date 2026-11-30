a = [int(x) for x in open("2.txt")]
otv = []
for i in range(len(a) - 1):
    minimal = min(a)
    if (a[i] % 33 == minimal) or (a[i+1] % 33 == minimal):
        otv.append(a[i] + a[i+1])
print(len(otv), max(otv))
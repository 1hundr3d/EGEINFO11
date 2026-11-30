a = [int(x) for x in open("3.txt")]
otv = []
for i in range(len(a)):
    for j in range(i+1, len(a)):
        if ((a[i] - a[j]) % 60 == 0) and (a[i] % 15 == 0 or a[j] % 15 == 0):
            otv.append(a[i] - a[j])
print(len(otv), max(otv))
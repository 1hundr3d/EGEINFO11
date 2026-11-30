a = [int(x) for x in open("2.txt")]
otv = []
amax = max([x for x in a if abs(x % 100) == 28])

for i in range(len(a) - 2):
    avg = (a[i] + a[i+1] + a[i+2]) / 3
    if ((100 <= abs(a[i]) <= 999) or (100 <= abs(a[i+1]) <= 999) or (100 <= abs(a[i+2]) <= 999)) and (avg > 0 and avg < amax):
        otv.append(a[i] + a[i+1] + a[i+2])
print(len(otv), max(otv))
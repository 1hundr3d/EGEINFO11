a = [int(x) for  x in open("1.txt")]
otv = []
amax = max([x for x in a if abs(x % 100) == 10])
for i in range(len(a) - 2):
    if ((not(1000 <= abs(a[i]) <= 9999)) and (not(1000 <= abs(a[i+1]) <= 9999)) and (not(1000 <= abs(a[i+2]) <= 9999))) and ((a[i] + a[i+1] + a[i+2]) > amax):
        otv.append(a[i] + a[i+1] + a[i+2])
print(len(otv), max(otv))
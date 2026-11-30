a = [int(x) for x in open("4.txt")]
minimal = min(x for x in a if x > 0 and x % 110 == 0)
otv = []
for i in range(len(a) - 1):
    if (a[i] + a[i+1]) < minimal:
        otv.append(a[i] + a[i+1])
print(len(otv), abs(max(otv)))
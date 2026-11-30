a = [int(x) for x in open("5.txt")]
otv = []
minimal = min(x for x in a if 100 <= x <= 999 and x % 10 == 5) 

for i in range(len(a) - 1):
    if (a[i] + a[i+1]) % minimal == 0 and ((100 <= a[i] <= 999) != (100 <= a[i+1] <= 999)):
        otv.append(a[i] + a[i+1])
print(len(otv), min(otv))
a = [int(x) for x in open("6.txt")]
otv = []
amin = min(x for x in a if x > 0 and x % 123 == 0)

for i in range(len(a) - 1):
    a2 = [a[i], a[i+1]]

    if sum(a2) < amin:
        otv.append(sum(a2))
print(len(otv), abs(max(otv)))
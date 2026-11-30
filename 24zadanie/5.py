f = open("5.txt").readline()
sogl = ["B", "C", "D", "F"] 
glas = ["A", "E", "U"]
i = 0
curr = 0
max_len = 0


while i < len(f) - 1:
    if f[i] in sogl and f[i + 1] in glas:
        curr += 1
        max_len = max(max_len, curr)
        i += 2
    else:
        curr = 0
        i += 1
print(max_len)
f = open("7.txt").readline()
valid_chars = set("0123456789ABCD")
even = "02468AC"
curr = 0
max_len = 0
pos = -1

for i in range(len(f)):
    if f[i] not in valid_chars:
        if pos >= 0:
            num_str = f[pos:i]
            if num_str[-1] in even:
                max_len = max(max_len, len(num_str))
        pos = -1
    else:
        if pos == -1:
            pos = i
if pos >= 0:
    num_str = f[pos:]
    if num_str[-1] in even:
        max_len = max(max_len, len(num_str))
print(max_len)



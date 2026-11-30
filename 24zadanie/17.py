f = open("17.txt").readline()
maxlen = 0
left = 0
cnt = 0

for right in range(len(f)):
    if f[right] == "X":
        cnt += 1
    while cnt > 140:
        if f[left] == "X":
            cnt -= 1
        left += 1

    curlen = right - left + 1
    if curlen > maxlen:
        maxlen = curlen
print(maxlen)
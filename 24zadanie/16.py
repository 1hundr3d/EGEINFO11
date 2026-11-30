f = open("16.txt").readline()

cnt = 0
left = 0
maxlen = 0
for right in range(len(f) - 1):
    if f[right] == "C" and f[right + 1] == "D":
        cnt += 1

    while cnt > 140:
        if f[left] == "C" and f[left+1] == "D":
            cnt -= 1
        left += 1

    curlen = right - left + 2
    if curlen > maxlen:
        maxlen = curlen
print(maxlen)
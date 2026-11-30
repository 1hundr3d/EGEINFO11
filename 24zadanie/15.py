s = open("15.txt").readline()

left = 0
maxlen = 0

for right in range(len(s) - 3):
    if s[right] == "X" and s[right + 1] == "Z" and s[right + 2] == "Z" and s[right+3] == "Y":
        left = right - 2

    curlen = right - left + 1
    if curlen > maxlen:
        maxlen = curlen
print(maxlen)
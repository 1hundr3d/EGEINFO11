f = open("14.txt").readline()

left = 0
cnt = 0
min_length = len(f)

for right in range(len(f) - 1):
    if f[right] == "A" and f[right+1] == "B":
        cnt += 1

    while cnt == 220:
        current_len = (right + 1) - left + 1
        if current_len < min_length:
            min_length = current_len

        if f[left] == "A" and f[left+1] == "B":
            cnt -= 1

        left += 1

print(min_length)
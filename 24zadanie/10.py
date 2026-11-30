f = open("10.txt").readline()

# cntW = 0
# cntN = 0
# pos = -1
# otv = []
# for i in range(len(f)):
#     if f[i].isdigit():
#         if pos <= 1 and cntN == 0:
#             if int(f[i]) % 2 == 0:
#                 pos = i
#                 cntN += 1
#             else:
#                 pos = -1
#         else:
#             if int(f[i]) % 2 == 0:
#                 otv.append(f[pos:i])
#                 cntN = 0
#     else:
#         if f[i] == "W":
#             cntW += 1
#         if cntW == 36:
#             otv.append(f[pos:i])
# print(otv)

cntW = 0
pos = -1
max_len = 0
for i in range(len(f)):
    if f[i] == "W":
        cntW += 1

    if f[i].isdigit() and (int(f[i]) % 2 == 0):
        if pos != -1 and cntW == 36:
            length = i - pos
            if length > max_len:
                max_len = length
        pos = i
        cntW = 0
print(max_len)
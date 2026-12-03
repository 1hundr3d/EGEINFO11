# 1 Задание

from itertools import product
k = 0
res = []
for s in product(sorted("РЯБИНА"), repeat=6):
    k += 1
    word = "".join(s)

    if k % 2 != 0 and word[0] not in "НРЯ" and word.count("А") != 0:
        res.append(k)
print(max(res))
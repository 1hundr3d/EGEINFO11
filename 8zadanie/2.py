# 2 Задание

from itertools import product
k = 0
res = []
for s in product(sorted("ВЕКТОР"), repeat=5):
    k += 1
    word = "".join(s)
    if k % 2 == 0 and word[0] not in "ВЕК" and word.count("Т") > 0:
        res.append(k)
print(min(res))
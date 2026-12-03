# 5 Задание
from itertools import product

k = 0
for s in product(sorted("АКЦЕНТ"), repeat=5):
    k += 1
    word = "".join(s)

    if k % 2 == 0 and word[0] not in "АЕК" and word.count("Т") >= 1:
        print(k)
        break

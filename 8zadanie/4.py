# 4 Задание
from string import printable
from itertools import product
numbers = printable[:16]
k = 0
for n in product(numbers, repeat=3):
    if n[0] == '0':
        continue
    num = "".join(n)

    if len(num) == len(set(num)) and int(num[0], 16) % 2 != int(num[1], 16) % 2 and int(num[1], 16) % 2 != int(num[2], 16) % 2:
        k += 1
print(k)
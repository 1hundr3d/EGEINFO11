# 3 Задание
from string import printable
from itertools import product
k = 0
numbers = printable[:15]
for n in product(numbers, repeat = 5):
    if n[0] == '0':
        continue
    num = "".join(n)
    if num.count("8") == 1 and len([x for x in num if int(x, 15) > 9]) >= 2:
        k += 1
print(k)

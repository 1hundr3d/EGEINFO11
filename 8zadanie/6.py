from itertools import permutations
k = set()
for s in permutations("сортировка"):
    a = "".join(s)
    s1 = a
    for el in "оаи":
        s1 = s1.replace(el, "а")
    for el in "сртвк":
        s1 = s1.replace(el, "б")
    if "ааа" not in s1 and "ббб" not in s1:
        k.add(a)
print(len(k))
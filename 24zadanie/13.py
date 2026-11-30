from re import *
f = open("13.txt").readline()

num = '([789][0789]*|0)'
match = f'{num}([-*]{num})+'
ans = [x.group() for x in finditer(match, f)]
print(max(len(x) for x in ans))
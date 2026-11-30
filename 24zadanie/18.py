from re import *
f = open("18.txt").readline()

num = "(0|[2345][02345]*)"
match = f"{num}([-*]{num})+"
ans = [x.group() for x in finditer(match, f)]
print(max(len(x) for x in ans))
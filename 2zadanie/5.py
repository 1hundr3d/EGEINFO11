# Задание 5
print("w x y z")
for w in 0,1:
    for x in 0,1:
        for y in 0,1:
            for z in 0,1:
                F = x and (z <= w) and not(y)
                if F == 1:
                    print(w,x,y,z)
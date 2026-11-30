# Задание 6
print("w x y z")
for w in 0,1:
    for x in 0,1:
        for y in 0,1:
            for z in 0,1:
                F = ((w == (not(x))) <= (not(z <= w))) or not(y)
                if F == 0:
                    print(w,x,y,z)
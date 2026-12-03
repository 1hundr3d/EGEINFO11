for A in range(1, 1000):
    if all( ((x&42 != 0) and (x&34 == 0)) <= (not(x&A == 0)) for x in range(1,1000)):
        print(A)
        break
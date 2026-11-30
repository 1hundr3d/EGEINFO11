for A in range(1, 1000):
    if all( (x&39 == 0) or ((x&42 == 0) <= (x&A != 0)) for x in range(1, 1000) ):
        print(A)
        break
for A in range(1, 1000):
    if all( x&51 == 0 or ((x&11 == 0) <= (x&A != 0)) for x in range(1, 1000) for y in range(1, 1000) ):
        print(A)
        break
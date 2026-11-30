for A in range(1, 1000):
    if all( (x&A != 0) <= ((x&12 == 0) <= (x&5 != 0)) for x in range(1, 1000) ):
        print(A)
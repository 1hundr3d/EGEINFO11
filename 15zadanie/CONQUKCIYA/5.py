for A in range(1, 1000):
    if all( (x&A != 0) <= (( (x&17 == 0) and (x&5 == 0) ) <= (x&3 != 0)) for x in range(1, 1000) ):
        print(A)
        
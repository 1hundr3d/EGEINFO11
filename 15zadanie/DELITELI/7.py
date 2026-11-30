for A in range(1, 1000):
    if all( (not(x%A == 0)) <= ( (x%36 == 0) <= (not(x%54==0)) ) for x in range(1, 1000) ):
        print(A)
        
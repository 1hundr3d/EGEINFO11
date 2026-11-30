for A in range(1, 1000):
    if all( (not(x % A == 0)) <= ( (x % 12 == 0) <= (not(x%14 == 0)) ) for x in range(1, 1000) for y in range(1, 1000) ):
        print(A)
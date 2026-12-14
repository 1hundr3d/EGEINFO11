for A in range(1, 1000):
    if all( (not(x % A == 0) and (x % 35 == 0)) <= (not(x % 21 == 0) or not(x % 35 == 0)) for x in range(1, 1000)):
        print(A)
        
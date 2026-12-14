for A in range(1, 1000):
    if all( (2*x + y != 100) or (x < y) or (A < x) for x in range(1, 1000) for y in range(1, 1000)):
        print(A)
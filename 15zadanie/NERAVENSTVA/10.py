for A in range(1, 1000):
    if all( (3*x + 2*y > A) or (y < x) or (x < 10) for x in range(1, 1000) for y in range(1, 1000) ):
        print(A)
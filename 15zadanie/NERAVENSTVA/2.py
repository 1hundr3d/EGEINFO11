for A in range(1, 1000):
    if all((x > A) or (y > A) or (y < x - 2) or (y > 2*x - 10) for x in range(1,1000) for y in range(1, 1000)):
        print(A)
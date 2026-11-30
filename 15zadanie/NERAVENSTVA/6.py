for A in range(1, 1000):
    if all( (x*y < A) or (x<y) or (8<=x) for x in range(1, 1000) for y in range(1, 1000) ):
        print(A)
        break
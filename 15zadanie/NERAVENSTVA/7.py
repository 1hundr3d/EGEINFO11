for A in range(1, 1000):
    if all( (69!=y+2*x) or (A<x) or (A<y) for x in range(1, 1000) for y in range(1, 1000)):
        print(A)
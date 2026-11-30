for A in range(1, 1000):
    if all( (x%A==0) or ( (70 <= x <= 90) <= (not(x%16==0)) ) for x in range(1, 1000) ):
        print(A)
        
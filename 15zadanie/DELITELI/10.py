for A in range(1, 1000):
    if all( (x % A == 0) or ((50 <= x <= 70) <= (not(x % 15 == 0))) for x in range(1, 1000) ):
        print(A)
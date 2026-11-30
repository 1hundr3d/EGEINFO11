for A in range(1, 1000):
    if all( (x%A == 0) or ((50 <= x <= 70) <= (not(x % 16 == 0))) for x in range(1, 1000) for y in range(1, 1000) ):
        print(A)
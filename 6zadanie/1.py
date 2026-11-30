from turtle import *

tracer(0)
k = 20
screensize(2500, 2500)

pd()
for _ in range(5):
    forward(9 * k)
    right(90)
    forward(3 * k)
    right(90)

pu()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * k, y * k)
        dot(3, "red")

exitonclick()
from turtle import *
tracer(0)

k = 20
pd()
for _ in range(2):
    forward(10 * k)
    right(90)
    forward(18 * k)
    right(90)

pu()
backward(6 * k)
right(90)
forward(14 * k)
left(90)

pd()
for _ in range(2):
    forward(17 * k)
    right(90)
    forward(5 * k)
    right(90)

pu()

for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * k, y * k)
        dot(3, "red")

exitonclick()
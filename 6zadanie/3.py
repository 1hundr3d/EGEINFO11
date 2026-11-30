from turtle import *
tracer(0)
k = 20
for _ in range(2):
    forward(1*k)
    right(90)
    backward(16*k)
    right(90)
pu()
backward(7*k)
right(90)
backward(10*k)
left(90)
pd()
for _ in range(2):
    forward(17*k)
    right(90)
    forward(7*k)
    right(90)
pu()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * k, y * k)
        dot(3, "red")
exitonclick()
from turtle import *
tracer(0)
k = 30
screensize(2500, 2500)
pd()
for _ in range(2):
    forward(25*k)
    left(270)
    forward(17*k)
    right(90)
pu()
forward(12*k)
right(90)
forward(9*k)
left(90)
pd()
for _ in range(2):
    forward(19*k)
    right(90)
    forward(11*k)
    right(90)
pu()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x*k, y*k)
        dot(3, "red")
exitonclick()
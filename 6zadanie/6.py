from turtle import *
tracer(0)
screensize(2500, 2500)
k = 30
pd()
for _ in range(4):
    forward(10*k)
    right(270)
pu()
forward(3*k)
right(270)
forward(5*k)
right(90)
pd()
for _ in range(2):
    forward(10*k)
    right(270)
    forward(12*k)
    right(270)
pu()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x*k, y*k)
        dot(4, "red")
exitonclick()
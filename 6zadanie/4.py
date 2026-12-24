from turtle import *
tracer(0)
screensize(2500, 2500)
k = 30
pd()
for _ in range(2):
    forward(14*k)
    right(90)
    forward(18*k)
    right(90)
pu()
forward(12*k)
right(90)
forward(7*k)
left(90)
pd()
for _ in range(2):
    forward(10*k)
    right(90)
    forward(7*k)
    right(90)
pu()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x*k, y*k)
        dot(3, "red")
exitonclick()

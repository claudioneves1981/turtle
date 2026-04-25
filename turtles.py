import turtle
import colorsys

s = turtle.Screen()
s.bgcolor("black")
s.tracer(2)
t = turtle.Turtle()
t.hideturtle()

for i in range(250):
    color = colorsys.hsv_to_rgb(i/250, 0.8, 0.7)
    t.pencolor(color)
    t.width(i/100 + 1)
    t.fd(i)
    t.lt(89)
    t.circle(i,60)
    t.lt(10)

turtle.done()
import turtle
import math

turtle.color("blue")

turtle.down()
turtle.goto(-200,0)

for x in range(-200,200):
    y=(1/100)*x**2
    turtle.goto(x,y)
 

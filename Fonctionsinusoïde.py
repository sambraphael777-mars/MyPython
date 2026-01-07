import turtle
import math

turtle.color("red")

turtle.up()
turtle.goto(-200,0)
turtle.down()

for x in range(-200,200):
    y=100*math.sin(x/20)
    turtle.goto(x,y) 
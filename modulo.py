import turtle
import math

n = 100
r = 200
table = 2

turtle.speed ("fastest")
turtle.color("red")

def coords(index, t_pts, rayon):
    angle = 2*math.pi*index/n
    x = r*math.cos(angle)
    y = r*math.sin(angle)
    return x,y

turtle.penup()
turtle.goto(r,0)
turtle.setheading(90)
turtle.pendown()
turtle.circle(r,360)
turtle.penup()

for i in range(n):
    x_depart,y_depart = coords(i, n, r)
    result = (table*i)%n
    x_fin,y_fin = coords(result, n, r)

    turtle.goto(x_depart,y_depart)
    turtle.pendown()
    turtle.goto(x_fin,y_fin)
    turtle.penup()

turtle.done()
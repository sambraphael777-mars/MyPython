import turtle

for i in range(3):
    turtle.color("blue")
    turtle.left(120)
    turtle.forward(256)
    
    for i in range(3):
        turtle.color("red")
        turtle.left(120)
        turtle.forward(128)
        
        for i in range(3):
            turtle.color("green")
            turtle.left(120)
            turtle.forward(64)
            
            for i in range(3):
                turtle.color("orange")
                turtle.left(120)
                turtle.forward(32)
                
turtle.done()
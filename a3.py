import turtle

# create turtle and screen
t = turtle.Turtle()
s = turtle.Screen() 

# set background color
s.bgcolor("black")

# set turtle speed and hide it
t.speed("fastest")
t.hideturtle()

#List of colors to use  
colors = ["red", "orange", "yellow", "green", "blue", "skyblue", "violet"]

#draw a colorful spiral
for x in range(300): #run for 300 times
    t.pencolor(colors[x % len(colors)])
    t.width(2)
    t.forward(x * 2)
    t.left(59)

# keep window open
turtle.done()
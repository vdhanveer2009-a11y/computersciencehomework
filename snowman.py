
import turtle

screen = turtle.Screen()
screen.setup(600, 600)
screen.bgcolor("lightblue")
screen.title("Christmas Snowman")

pen = turtle.Turtle()
pen.speed(0)
pen.pensize(2)

def circle(x, y, radius, colour):
    pen.penup()
    pen.goto(x, y - radius)
    pen.pendown()
    pen.color("black", colour)
    pen.begin_fill()
    pen.circle(radius)
    pen.end_fill()

def line(x1, y1, x2, y2, colour, width):
    pen.penup()
    pen.goto(x1, y1)
    pen.pendown()
    pen.color(colour)
    pen.pensize(width)
    pen.goto(x2, y2)
    pen.pensize(2)

# Body
circle(0, -150, 100, "white")
circle(0, 20, 70, "white")

#Eyes
circle(-25, 45, 7, "black")
circle(25, 45, 7, "black")

#nose
pen.penup()
pen.goto(0, 25)
pen.pendown()
pen.color("orange")
pen.begin_fill()
pen.goto(45, 15)
pen.goto(0, 5)
pen.goto(0, 25)
pen.end_fill()

# Mouth
for x in [-25, -12, 0, 12, 25]:
    circle(x, -5, 3, "black")

# Buttons
circle(0, -75, 7, "black")
circle(0, -110, 7, "black")
circle(0, -145, 7, "black")

# Arms
line(-75, -80, -145, -30, "brown", 6)
line(75, -80, 145, -30, "brown", 6)

# Hat
pen.color("black", "black")
pen.penup()
pen.goto(-65, 90)
pen.pendown()
pen.begin_fill()
for point in [(-65, 90), (65, 90), (65, 105), (-65, 105)]:
    pen.goto(point)
pen.goto(-65, 90)
pen.end_fill()

pen.penup()
pen.goto(-45, 105)
pen.pendown()
pen.begin_fill()
for point in [(-45, 105), (-45, 180), (45, 180), (45, 105)]:
    pen.goto(point)
pen.goto(-45, 105)
pen.end_fill()

# Red scarf
pen.color("red")
pen.pensize(12)
pen.penup()
pen.goto(-65, -40)
pen.pendown()
pen.goto(65, -40)
pen.goto(45, -100)

pen.hideturtle()
turtle.done()



"""
Turtle documentation
https://docs.python.org/3/library/turtle.html#module-turtle

Colors
https://trinket.io/docs/colors


"""

from turtle import Turtle, Screen
import random as r


t = Turtle()
screen = Screen()
screen.colormode(255)


t.shape('arrow')
# “arrow”, “turtle”, “circle”, “square”, “triangle”, “classic”
t.color("dark salmon")
t.speed("fastest")


colors = ['black', 'red', 'green', 'blue', 'cyan', 'yellow', 'magenta', 'cornflower blue', "light blue",
          "forest green", "blanched almond", "orange", "firebrick", "rosy brown", "violet", "pale violet red"]

def square(size):
    """Draw a square"""
    for _ in range(4):
        t.forward(size)
        t.right(90)


def dashed_line(length_of_line, length_of_gap, repeat_x_times):
    """Draws a dashed line. Define length of the line and gap. Then define how many times it will repeat"""
    for _ in range(repeat_x_times):
        t.pendown()
        t.fd(length_of_line)
        t.penup()
        t.fd(length_of_gap)


def more_sides_each_time(top_no_of_sides):
    no_of_sides = 3
    for n in range(top_no_of_sides):
        t.pencolor(r.choice(colors))
        for n in range(no_of_sides):
            t.fd(100)
            t.right(360 / no_of_sides)
        no_of_sides += 1


def circle(size, color):
    t.pencolor(color)
    for _ in range(40):
        t.fd(size)
        t.lt(9)


def random_color():
    rc = r.randint(0, 255)
    b = r.randint(0, 255)
    g = r.randint(0, 255)
    random_color = (rc, b, g)
    return random_color


def random_green():
    rc = r.randint(0, 30)
    b = r.randint(50, 255)
    g = r.randint(0, 30)
    random_color = (rc, b, g)
    return random_color


def randon_walk(iterations, distance_drawn):
    t.width(5)
    direction = [0, 90, 270]
    for i in range(iterations):
        t.color(random_color())
        t.fd(distance_drawn)
        t.left(r.choice(direction))


###################################################

for _ in range(40):
    circle(30, random_green())
    t.lt(9)

















screen.exitonclick()
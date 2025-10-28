import turtle
t = turtle


def forward():
    t.fd(10)


def backwards():
    t.back(10)


def left():
    t.left(10)


def right():
    t.right(10)


def clear_screen():
    t.clear()
    t.penup()
    t.home()
    t.pendown()


t.listen()
t.onkeypress(forward, "Up")
t.onkeypress(backwards, "Down")
t.onkeypress(left, "Left")
t.onkeypress(right, "Right")
t.onkey(clear_screen, "c")



screen = (t.Screen())
screen.exitonclick()
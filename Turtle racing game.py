from turtle import Turtle, Screen
import random

screen = Screen()
screen.setup(width=600, height=400)
bet = screen.numinput(title="Make a bet", prompt="Which turtle will win(1-6?  ")
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
y_positions = [-100, -50, 0, 50, 100, 150]
all_turtles = []


for i in range(6):
    racing_turtle = Turtle(shape="turtle")
    racing_turtle.penup()
    racing_turtle.fillcolor(colors[i])
    racing_turtle.goto(x=-250, y=-y_positions[i]+50)
    all_turtles.append(racing_turtle)

we_have_a_winner = False

racing_turtle.speed("fastest")
while not we_have_a_winner:
    for turtle in all_turtles:
        random_distance = random.randint(0, 20)
        turtle.fd(random_distance)
        if turtle.xcor() > 260:
            winner = turtle.fillcolor()
            we_have_a_winner = True

bet_index = int(bet - 1)
bet_color = colors[bet_index]

if bet_color == winner:
    print(f"You win! {winner} turtle is the winner!")
else:
    print(f"You lost! {winner} turtle is the winner!")
    print(f"You betted on {bet_color} turtle")




screen.exitonclick()

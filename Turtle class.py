# from turtle import Turtle, Screen
#
# t = Turtle()
# t.shape("turtle")
# t.color('Blue')
# t.fd(100)
#
#
# my_screen = Screen()
# my_screen.exitonclick()
# print(my_screen.canvwidth)

from prettytable import PrettyTable
t = PrettyTable()

t.add_column("Name", ['Oujacgu', 'Sqyurtke', 'Cgarnabdr'])
t.add_column("Type", ['Electric', "Water", "Fire"])
t.align = 'l'
print(t)
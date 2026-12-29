import turtle as t
import random

tim = t.Turtle()
colours = [
    "red",
    "green",
    "blue",
    "yellow",
    "orange",
    "purple",
    "pink",
    "cyan",
    "magenta"
]
tim.pensize(15)
tim.speed("fastest")
directions = [0,90,180,270]

for _ in range(200):
    tim.color(random.choice(colours))
    tim.forward(30)
    tim.setheading(random.choice(directions))

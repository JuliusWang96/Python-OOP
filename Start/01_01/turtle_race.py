import turtle
import random

screen = turtle.Screen()
screen.title("Turtle Race")
screen.bgcolor("lightblue")
screen.setup(600,600)

# Chequered flag
pen = turtle.Turtle(visible=False)
pen.shape("square")
pen.color("black")
pen.speed(10)
pen.penup()
pen.goto(200,200)
pen.pendown()
pen.setheading(270)

for i in range(20):
    pen.stamp()
    pen.forward(20)
    if i % 2 == 0:
        pen.color("white")

    else:
        pen.color("black")
        
turtle.done()

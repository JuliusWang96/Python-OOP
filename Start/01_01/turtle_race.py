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

# First contestant
james = turtle.Turtle()
james.shape("turtle")
james.color("red")
james.penup()
james.goto(-200, -100)

for i in range(10):
    james.right(36)

# Second contestant
julius = turtle.Turtle()
julius.shape("turtle")
julius.color("green")
julius.penup()
julius.goto(-200, 100)

for i in range(10):
    julius.right(36)

# The race!
while james.xcor() < 200 and julius.xcor() < 200:
    james.forward(random.randint(1,10))
    julius.forward(random.randint(1,10))

turtle.done()

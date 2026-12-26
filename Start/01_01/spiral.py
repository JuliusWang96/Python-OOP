# Import the Turtle Graphics module
import turtle

# Creat a window where we will do our drawing
screen = turtle.Screen()
screen.setup(500,500) # Set the dimension of the turtle graphics window
screen.bgcolor("black") # Set the background color of the turtle graphics window

# Create a turtle called sally (with a lower case "a")
sally = turtle.Turtle()
sally.speed(10) # Set the speed of the turtle to 10 (fastest)
sally.width(3) # Set the width of the turtle's pen to 3

# Define some colours - Remember that colours can be defined by name or by RGB values
colors = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]

# Make a loop - it will run 100 times
for x in range(100):
    # Cycle through the colours ("Q" is the magic key)
    sally.pencolor(colors[x % 7]) # Cycle through the colours in the list
    # Move sally forward by an amount related to the loop counter
    sally.forward(x * 4) # Move sally forward by an amount related to the loop counter
    # Rotate sally just less than 60% so we get the spiral effect.
    sally.left(59) # Rotate sally just less than 60% so we get the spiral effect.

# Hide sally now her work is done
sally.hideturtle()
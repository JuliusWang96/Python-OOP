"""
Class Properties
"""

class Rectangle:
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def display_area(self):
        print("Area of rectangle: {self.base * self.height} square units.")

new_rectangle= Rectangle(10, 5)
new_rectangle.display_area()

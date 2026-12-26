"""
Class Properties
"""

class Rectangle:
    def __init__(self, base, height):
        self.base = base
        self.height = height

new_rectangle= Rectangle(10, 5)
print(new_rectangle.base)
print(new_rectangle.height)

new_rectangle.base = 15
print()
print(new_rectangle.base)


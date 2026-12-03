# Question 21: Write a function to calculate the area of a circle

import math

def circle_area(radius):
    """Calculate the area of a circle"""
    return math.pi * radius ** 2

# Test the function
radius = float(input("Enter the radius of the circle: "))
area = circle_area(radius)
print(f"The area of a circle with radius {radius} is: {area:.2f}")

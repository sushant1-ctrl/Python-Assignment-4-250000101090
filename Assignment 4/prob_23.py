# Question 23: Write a function to calculate the area of a triangle

def triangle_area(base, height):
    """Calculate the area of a triangle"""
    return 0.5 * base * height

# Test the function
base = float(input("Enter the base: "))
height = float(input("Enter the height: "))

area = triangle_area(base, height)
print(f"The area of the triangle is: {area}")

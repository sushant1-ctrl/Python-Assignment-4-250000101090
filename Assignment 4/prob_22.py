# Question 22: Write a function to calculate the perimeter of a rectangle

def rectangle_perimeter(length, width):
    """Calculate the perimeter of a rectangle"""
    return 2 * (length + width)

# Test the function
length = float(input("Enter the length: "))
width = float(input("Enter the width: "))

perimeter = rectangle_perimeter(length, width)
print(f"The perimeter of the rectangle is: {perimeter}")

# Question 2: Write a function to find the maximum of three numbers

def find_max(a, b, c):
    """Find the maximum of three numbers"""
    return max(a, b, c)

# Test the function
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))

result = find_max(num1, num2, num3)
print(f"The maximum of {num1}, {num2}, and {num3} is: {result}")

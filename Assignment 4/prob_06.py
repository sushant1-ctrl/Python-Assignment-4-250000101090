# Question 6: Write a function to calculate factorial using recursion

def factorial(n):
    """Calculate factorial of n using recursion"""
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

# Test the function
num = int(input("Enter a number: "))
if num < 0:
    print("Factorial is not defined for negative numbers")
else:
    result = factorial(num)
    print(f"The factorial of {num} is: {result}")

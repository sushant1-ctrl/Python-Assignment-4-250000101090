# Question 15: Write a function to find the GCD of two numbers

def gcd(a, b):
    """Find the Greatest Common Divisor using Euclidean algorithm"""
    while b:
        a, b = b, a % b
    return a

# Test the function
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = gcd(abs(num1), abs(num2))
print(f"The GCD of {num1} and {num2} is: {result}")

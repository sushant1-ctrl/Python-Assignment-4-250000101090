# Question 16: Write a function to find the LCM of two numbers

def gcd(a, b):
    """Find the Greatest Common Divisor"""
    while b:
        a, b = b, a % b
    return a

def lcm(a, b):
    """Find the Least Common Multiple"""
    return abs(a * b) // gcd(a, b)

# Test the function
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = lcm(num1, num2)
print(f"The LCM of {num1} and {num2} is: {result}")

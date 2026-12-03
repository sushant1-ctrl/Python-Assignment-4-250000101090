# Question 44: Write a function to calculate power using recursion

def power(base, exponent):
    """Calculate base^exponent using recursion"""
    if exponent == 0:
        return 1
    elif exponent < 0:
        return 1 / power(base, -exponent)
    else:
        return base * power(base, exponent - 1)

# Test the function
base = float(input("Enter the base: "))
exponent = int(input("Enter the exponent: "))

result = power(base, exponent)
print(f"{base}^{exponent} = {result}")

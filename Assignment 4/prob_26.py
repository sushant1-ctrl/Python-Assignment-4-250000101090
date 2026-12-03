# Question 26: Write a function to find the sum of digits of a number

def sum_of_digits(num):
    """Calculate the sum of digits of a number"""
    return sum(int(digit) for digit in str(abs(num)))

# Test the function
number = int(input("Enter a number: "))
result = sum_of_digits(number)
print(f"The sum of digits of {number} is: {result}")

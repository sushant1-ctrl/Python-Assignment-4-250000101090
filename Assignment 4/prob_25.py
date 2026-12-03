# Question 25: Write a function to check if a number is Armstrong number

def is_armstrong(num):
    """Check if a number is an Armstrong number"""
    num_str = str(num)
    power = len(num_str)
    sum_of_powers = sum(int(digit) ** power for digit in num_str)
    return sum_of_powers == num

# Test the function
number = int(input("Enter a number: "))
if is_armstrong(number):
    print(f"{number} is an Armstrong number")
else:
    print(f"{number} is not an Armstrong number")

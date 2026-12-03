# Question 7: Write a function to check if a number is within a range

def is_in_range(num, start, end):
    """Check if a number is within a given range (inclusive)"""
    return start <= num <= end

# Test the function
number = float(input("Enter a number: "))
start_range = float(input("Enter start of range: "))
end_range = float(input("Enter end of range: "))

if is_in_range(number, start_range, end_range):
    print(f"{number} is within the range [{start_range}, {end_range}]")
else:
    print(f"{number} is NOT within the range [{start_range}, {end_range}]")

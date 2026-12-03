# Question 50: Write a function to calculate the median of a list

def calculate_median(numbers):
    """Calculate the median of a list of numbers"""
    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    
    if n == 0:
        return None
    
    if n % 2 == 1:
        return sorted_numbers[n // 2]
    else:
        return (sorted_numbers[n // 2 - 1] + sorted_numbers[n // 2]) / 2

# Test the function
n = int(input("How many numbers? "))
numbers = []
for i in range(n):
    num = float(input(f"Enter number {i+1}: "))
    numbers.append(num)

median = calculate_median(numbers)
print(f"The median is: {median}")

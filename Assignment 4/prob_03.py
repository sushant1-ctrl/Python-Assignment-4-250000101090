# Question 3: Write a function to calculate the sum of numbers in a list

def sum_list(numbers):
    """Calculate the sum of all numbers in a list"""
    return sum(numbers)

# Test the function
n = int(input("How many numbers? "))
numbers = []
for i in range(n):
    num = float(input(f"Enter number {i+1}: "))
    numbers.append(num)

result = sum_list(numbers)
print(f"The sum of the list is: {result}")

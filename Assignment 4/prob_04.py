# Question 4: Write a function to multiply all numbers in a list

def multiply_list(numbers):
    """Multiply all numbers in a list"""
    result = 1
    for num in numbers:
        result *= num
    return result

# Test the function
n = int(input("How many numbers? "))
numbers = []
for i in range(n):
    num = float(input(f"Enter number {i+1}: "))
    numbers.append(num)

result = multiply_list(numbers)
print(f"The product of all numbers is: {result}")

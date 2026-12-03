# Question 33: Write a function to find the second largest number in a list

def second_largest(lst):
    """Find the second largest number in a list"""
    if len(lst) < 2:
        return None
    
    unique_numbers = list(set(lst))
    unique_numbers.sort(reverse=True)
    
    return unique_numbers[1] if len(unique_numbers) >= 2 else None

# Test the function
n = int(input("How many numbers? "))
numbers = []
for i in range(n):
    num = float(input(f"Enter number {i+1}: "))
    numbers.append(num)

result = second_largest(numbers)
if result is not None:
    print(f"The second largest number is: {result}")
else:
    print("Not enough unique numbers to find second largest")

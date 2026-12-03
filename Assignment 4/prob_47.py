# Question 47: Write a function to check if a list is sorted

def is_sorted(lst, ascending=True):
    """Check if a list is sorted"""
    if ascending:
        return all(lst[i] <= lst[i+1] for i in range(len(lst)-1))
    else:
        return all(lst[i] >= lst[i+1] for i in range(len(lst)-1))

# Test the function
n = int(input("How many numbers? "))
numbers = []
for i in range(n):
    num = float(input(f"Enter number {i+1}: "))
    numbers.append(num)

if is_sorted(numbers):
    print("The list is sorted in ascending order")
elif is_sorted(numbers, ascending=False):
    print("The list is sorted in descending order")
else:
    print("The list is not sorted")

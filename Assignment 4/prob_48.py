# Question 48: Write a function to rotate a list by k positions

def rotate_list(lst, k):
    """Rotate a list by k positions to the right"""
    if not lst:
        return lst
    k = k % len(lst)  # Handle k larger than list length
    return lst[-k:] + lst[:-k]

# Test the function
numbers = [1, 2, 3, 4, 5, 6, 7]
k = int(input("Enter rotation positions: "))

rotated = rotate_list(numbers, k)
print(f"Original list: {numbers}")
print(f"Rotated by {k} positions: {rotated}")

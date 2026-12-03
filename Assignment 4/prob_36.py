# Question 36: Write a function to find common elements between two lists

def find_common(list1, list2):
    """Find common elements between two lists"""
    return list(set(list1) & set(list2))

# Test the function
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]

common = find_common(list1, list2)
print(f"List 1: {list1}")
print(f"List 2: {list2}")
print(f"Common elements: {common}")

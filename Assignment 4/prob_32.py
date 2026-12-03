# Question 32: Write a function to remove duplicates from a list

def remove_duplicates(lst):
    """Remove duplicates from a list while preserving order"""
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

# Test the function
n = int(input("How many elements? "))
elements = []
for i in range(n):
    element = input(f"Enter element {i+1}: ")
    elements.append(element)

unique_list = remove_duplicates(elements)
print(f"Original list: {elements}")
print(f"List without duplicates: {unique_list}")

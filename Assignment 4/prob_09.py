# Question 9: Write a function to create a list of unique elements

def get_unique(lst):
    """Return a list of unique elements"""
    return list(set(lst))

# Test the function
n = int(input("How many elements? "))
elements = []
for i in range(n):
    element = input(f"Enter element {i+1}: ")
    elements.append(element)

unique_elements = get_unique(elements)
print(f"Original list: {elements}")
print(f"Unique elements: {unique_elements}")

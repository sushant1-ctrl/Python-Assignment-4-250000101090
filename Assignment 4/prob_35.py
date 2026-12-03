# Question 35: Write a function to sort a list of tuples by the second element

def sort_by_second(lst):
    """Sort a list of tuples by the second element"""
    return sorted(lst, key=lambda x: x[1])

# Test the function
tuples = [(1, 5), (3, 2), (2, 8), (4, 1)]
sorted_tuples = sort_by_second(tuples)
print(f"Original list: {tuples}")
print(f"Sorted by second element: {sorted_tuples}")

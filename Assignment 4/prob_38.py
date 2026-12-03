# Question 38: Write a function to flatten a nested list

def flatten_list(nested_list):
    """Flatten a nested list"""
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(flatten_list(item))
        else:
            result.append(item)
    return result

# Test the function
nested = [1, [2, 3], [4, [5, 6]], 7, [8, 9]]
flat = flatten_list(nested)
print(f"Nested list: {nested}")
print(f"Flattened list: {flat}")

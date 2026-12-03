# Question 34: Write a function to merge two dictionaries

def merge_dictionaries(dict1, dict2):
    """Merge two dictionaries"""
    result = dict1.copy()
    result.update(dict2)
    return result

# Test the function
dict1 = {'a': 1, 'b': 2, 'c': 3}
dict2 = {'c': 4, 'd': 5, 'e': 6}

merged = merge_dictionaries(dict1, dict2)
print(f"Dictionary 1: {dict1}")
print(f"Dictionary 2: {dict2}")
print(f"Merged dictionary: {merged}")

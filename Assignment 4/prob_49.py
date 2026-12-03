# Question 49: Write a function to find the intersection of multiple lists

def intersection(*lists):
    """Find the intersection of multiple lists"""
    if not lists:
        return []
    result = set(lists[0])
    for lst in lists[1:]:
        result &= set(lst)
    return list(result)

# Test the function
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]
list3 = [4, 5, 6, 8, 9]

result = intersection(list1, list2, list3)
print(f"List 1: {list1}")
print(f"List 2: {list2}")
print(f"List 3: {list3}")
print(f"Intersection: {result}")

# Question 46: Write a function to convert a string to title case

def to_title_case(text):
    """Convert a string to title case"""
    return text.title()

# Test the function
text = input("Enter a string: ")
title_case = to_title_case(text)
print(f"Original: {text}")
print(f"Title case: {title_case}")

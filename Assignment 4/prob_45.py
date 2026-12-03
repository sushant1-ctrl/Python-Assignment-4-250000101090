# Question 45: Write a function to remove all whitespace from a string

def remove_whitespace(text):
    """Remove all whitespace from a string"""
    return ''.join(text.split())

# Test the function
text = input("Enter a string: ")
no_whitespace = remove_whitespace(text)
print(f"Original: '{text}'")
print(f"Without whitespace: '{no_whitespace}'")

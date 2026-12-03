# Question 5: Write a function to reverse a string

def reverse_string(text):
    """Reverse a string"""
    return text[::-1]

# Test the function
text = input("Enter a string: ")
reversed_text = reverse_string(text)
print(f"Original string: {text}")
print(f"Reversed string: {reversed_text}")

# Question 13: Write a function to check if a string is a palindrome

def is_palindrome(text):
    """Check if a string is a palindrome"""
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]

# Test the function
text = input("Enter a string: ")
if is_palindrome(text):
    print(f"'{text}' is a palindrome")
else:
    print(f"'{text}' is not a palindrome")

# Question 8: Write a function to count uppercase and lowercase letters

def count_case(text):
    """Count uppercase and lowercase letters in a string"""
    uppercase = sum(1 for c in text if c.isupper())
    lowercase = sum(1 for c in text if c.islower())
    return uppercase, lowercase

# Test the function
text = input("Enter a string: ")
upper, lower = count_case(text)
print(f"Uppercase letters: {upper}")
print(f"Lowercase letters: {lower}")

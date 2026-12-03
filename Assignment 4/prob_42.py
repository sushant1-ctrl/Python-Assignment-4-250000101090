# Question 42: Write a function to find the longest word in a string

def longest_word(text):
    """Find the longest word in a string"""
    words = text.split()
    if not words:
        return ""
    return max(words, key=len)

# Test the function
text = input("Enter a sentence: ")
longest = longest_word(text)
print(f"The longest word is: '{longest}' (length: {len(longest)})")

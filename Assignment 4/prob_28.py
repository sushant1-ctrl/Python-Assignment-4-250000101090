# Question 28: Write a function to count vowels in a string

def count_vowels(text):
    """Count the number of vowels in a string"""
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)

# Test the function
text = input("Enter a string: ")
vowel_count = count_vowels(text)
print(f"Number of vowels in '{text}': {vowel_count}")

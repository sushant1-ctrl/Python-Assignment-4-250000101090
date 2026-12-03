# Question 29: Write a function to count consonants in a string

def count_consonants(text):
    """Count the number of consonants in a string"""
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char.isalpha() and char not in vowels)

# Test the function
text = input("Enter a string: ")
consonant_count = count_consonants(text)
print(f"Number of consonants in '{text}': {consonant_count}")

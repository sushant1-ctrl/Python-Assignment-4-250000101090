# Question 41: Write a function to count word frequency in a string

def word_frequency(text):
    """Count the frequency of each word in a string"""
    words = text.lower().split()
    frequency = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1
    return frequency

# Test the function
text = input("Enter a sentence: ")
freq = word_frequency(text)
print("Word frequencies:")
for word, count in freq.items():
    print(f"  {word}: {count}")

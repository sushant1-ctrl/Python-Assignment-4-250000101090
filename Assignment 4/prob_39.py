# Question 39: Write a function to check if two strings are anagrams

def are_anagrams(str1, str2):
    """Check if two strings are anagrams"""
    return sorted(str1.lower()) == sorted(str2.lower())

# Test the function
string1 = input("Enter first string: ")
string2 = input("Enter second string: ")

if are_anagrams(string1, string2):
    print(f"'{string1}' and '{string2}' are anagrams")
else:
    print(f"'{string1}' and '{string2}' are not anagrams")

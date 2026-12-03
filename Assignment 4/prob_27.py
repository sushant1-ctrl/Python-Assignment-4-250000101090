# Question 27: Write a function to reverse a number

def reverse_number(num):
    """Reverse the digits of a number"""
    sign = -1 if num < 0 else 1
    return sign * int(str(abs(num))[::-1])

# Test the function
number = int(input("Enter a number: "))
reversed_num = reverse_number(number)
print(f"Original number: {number}")
print(f"Reversed number: {reversed_num}")

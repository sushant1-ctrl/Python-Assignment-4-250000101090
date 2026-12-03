def calculate_sum(*args):
    total = 0
    for num in args:
        total += num
    return total

result1 = calculate_sum(10, 20)
result2 = calculate_sum(5, 10, 15, 20)
result3 = calculate_sum(1, 2, 3, 4, 5, 6)

print("Sum of 10, 20:", result1)
print("Sum of 5, 10, 15, 20:", result2)
print("Sum of 1, 2, 3, 4, 5, 6:", result3)

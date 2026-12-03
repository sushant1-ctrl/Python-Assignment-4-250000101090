# Question 14: Write a function to generate Fibonacci sequence

def fibonacci(n):
    """Generate first n Fibonacci numbers"""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    
    fib_list = [0, 1]
    for i in range(2, n):
        fib_list.append(fib_list[-1] + fib_list[-2])
    return fib_list

# Test the function
n = int(input("How many Fibonacci numbers? "))
result = fibonacci(n)
print(f"First {n} Fibonacci numbers: {result}")

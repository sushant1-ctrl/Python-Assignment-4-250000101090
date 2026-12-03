# Question 40: Write a function to find all prime numbers up to n

def primes_up_to_n(n):
    """Find all prime numbers up to n using Sieve of Eratosthenes"""
    if n < 2:
        return []
    
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i*i, n + 1, i):
                is_prime[j] = False
    
    return [i for i in range(n + 1) if is_prime[i]]

# Test the function
n = int(input("Enter a number: "))
primes = primes_up_to_n(n)
print(f"Prime numbers up to {n}: {primes}")

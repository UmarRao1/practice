# G7. Prime numbers. Write is_prime(n) , then primes_between(a, b) that uses is_prime to list every prime from a to b.
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def primes_between(a, b):
    return [num for num in range(a, b + 1) if is_prime(num)]

print(is_prime(29), is_prime(21))
print(primes_between(10, 30))
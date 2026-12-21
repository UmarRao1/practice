#  F2. factorial(n) returns n! (5! = 5 × 4 × 3 × 2 × 1). print(factorial(5))
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))

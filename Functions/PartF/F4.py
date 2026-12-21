# F4. fib(n) returns the nth Fibonacci number (0, 1, 1, 2, 3, 5, …). Print the first ten.
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

print([fib(i) for i in range(10)])
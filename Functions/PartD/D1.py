# D1. add_all(*numbers) adds any number of values.
def add_all(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total

print(add_all(5, 10), add_all(1, 2, 3, 4, 5))

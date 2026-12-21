# E6. Use filter() with a lambda to keep only the even numbers of the same list.
nums = [1, 2, 3, 4, 5, 6]
evens = list(filter(lambda n: n % 2 == 0, nums))
print(evens)
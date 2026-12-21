# E5. Use map() with a lambda to double every number in nums = [1, 2, 3, 4, 5, 6] .
nums = [1, 2, 3, 4, 5, 6]
doubled = list(map(lambda n: n * 2, nums))
print(doubled)
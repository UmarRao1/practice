# B8. min_max(numbers) returns two values: the smallest and the largest number in a list. Then unpack them into two variables.
def min_max(numbers):
    return min(numbers), max(numbers)

print(min_max([50, 60, 70 ,45, 12, 78, 3, 56]))
lowest, highest = min_max([50, 60, 70 ,45, 12, 78, 3, 56])
print(lowest, highest)
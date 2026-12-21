# E10. Write apply_twice(func, value) that calls func on the value two times. 
# A function can be passed like any other value.
def apply_twice(func, value):
    return func(func(value))
print(apply_twice(lambda n : n + 3, 10))
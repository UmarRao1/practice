# E1. A variable count = 0 is outside the function. Write increase() that adds 1 to it using global . Call it three times.
count = 0

def increase():
    global count
    count += 1

increase()
increase()
increase()
print(count)
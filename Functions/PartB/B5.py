# B5. max_of_three(a, b, c) returns the largest number. Don’t use the built-in max() .
def max_of_three(a, b ,c):
    if a >= b and a >= c:
        return a
    elif b >=a and b>=c:
        return b
    else:
        return c

print(max_of_three(20,80,90))
            
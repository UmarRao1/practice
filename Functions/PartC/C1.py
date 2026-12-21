# Part C: Default and keyword arguments 
# C1. greet(name, message="Good morning") : the message is optional.
def greet(name, message="Good Morning!"):
    print(f"{message},{name}")

greet(" Umar")
greet("Ali", " Asalam O Alikum")
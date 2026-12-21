# Part A: Defining and calling functions A1.
# Write a function greet() that prints a welcome message. Call it once.
def greet():
    print("Asalam-O-Alikum! Welcome to Python Class")

greet()


# A2. Write print_line() that prints 30 dashes. 
# Use it to print a line above and below the word Report .
def print_line():
    print("-" * 30)
    
print_line()
print("Report")
print_line()


# A3. Write greet_student(name) that welcomes a student by name. 
# Call it for two students.
def greet_student(name):
    print("WelCome!", name)
    
greet_student("Ayesha")
greet_student("Bilal")

# A4. Write show_info(name, city) with two parameters.
def show_info(name, city):
    print(name, "lives in ",city)

show_info("Umar","Bahawalpur")


# A5. Write table_of(n) that prints the multiplication table of n from 1 to 10.
def table_of(n):
    for i in range(1,11):
        print(f"{n} * {i} = {n*i}")

table_of(9)
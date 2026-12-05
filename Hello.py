print ("Hello world!")

# 'This is a Comment'
# "TASK 1, Three Types of Comments".
# SINGLE LINE COMMENT.
print ("Welcome to class Python.") # INLINE COMMENT This is just a simple program for practie
# This simply a practice for comment noting important ignore it.
# print("Welcome to class Python.")


# TASK 2
name = " ALI,"
age =  21
City = ", Multan,"
CGPA = 3.45
print(name, age, City, CGPA )
print(name + City )

# TASK 3
x, y, z = "Lahore","Karachi","Quetta"
a, b, c = 0, 0, 0
cities = [" Peshawar", "Multan", "Sialkot"]
e, d, f = cities
print(x, y, z, a,b,c,d,e,f) 


# TASK 4
# "2nd_place" is invalid because variable names cannot be start with number 0r special character
# "second_place" is Valid, Now this is valid variable number
# "my-name" is invalid because hyphens are not allowed in variable names replace hyphen with underscore
# "my_name" is Valid now 
# "class" is invalid becaue we use that for making class in python
# "class_name" it is valid if u want to use class as a variable name
#"_total" and "studentName" they are both are valid variable names can start with underscore and studentName is also valid variable
# "total marks" is invaid because it is not allowed to add an empty space between variable name add underscore between them to make it valid. "total_marks" it is valid now. 

# TASK 5
marks = 85
Marks = "eighty five"
print( marks) 
print(Marks)
value = 10  
print(type(value))
value = "ten"
print(type(value))


# TASK 6
StudentFirstName = "Sara" # Camel case Variable that Python Programmers use.
studentfirstname = "SARA" # Pascal case Variablwe name that Python Prorammers mostlyu use.
student_first_name = "SARA" # Snake Case Variable that mostly python programmers use.
print(StudentFirstName)
print(studentfirstname)
print(student_first_name)  


# PART B NUMBERS
# TASK 7 int, float, complex
x = 1
y = 2.8
z = 1j
print(type(x), type(y), type(z))

# TASK 9 Arithmetic
a = 17
b = 5
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**b) 

# TASK 10 Number functions
x = -7.65 
print (abs(x))
print(round(x,1))
print(round(x))
print(pow(2,10))
print(divmod(125,60))

# TASK 11 Complex numbers
z = 3+5j
print(z.real)
print(z.imag)

# TASK 12
import random
print(random.randrange(1, 10)) # smallest number will be 1 and largest number will be 9.


# PART C TYPE CASTING
# TASK 13 Numeric Casting
x= 1
y=2.8
print(float(x))
print(int(y))
print(complex(x))

# TASK 14
print(int(1))
print(int(2.8))
print(int("3"))
print(float(1))
print(float(2.8))
print(float("3"))
print(float("4.2"))
print(str(2))
print(str(3.0))


# TASK 15
print("45" + "55")
print(int(45) + int(55))
age = 21
print("ALI is " + str(age) + " years old")

# TASK 16

price = "1250.50"
qty = "3"
subtotal = float(price) * int(qty)
total = subtotal * 1.10
print(subtotal)
print(round(total, 2))
print(round(total))


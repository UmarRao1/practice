# 1 FRUIT MARKET
# fruits = ["mango", "guava","banana","apple","orange","grapes","peach"]
# print(type(fruits))
# print(len(fruits))
# print(fruits[-2])
# print(fruits[2:4])
# print(fruits[0:3])
# print(fruits[4:])
# print(fruits[-3:-1])

# # 2  Mixed dat types
# student = ["Hamza", 20, True, 3.45]
# print(student)
# print(type(student[0]))
# print(type(student[1]))
# print(type(student[2]))
# print(type(student[3]))
# cities = ("Lahore","Multan","Quetta")
# print(list(cities))
# print(type(list(cities)))

# # 3 Change the colors
# colors = ["Red","Green","Blue","Yellow","Black"]
# colors.insert(0,"White")
# print(colors)
# colors[2]=("Pink")
# colors[4]=("Purple")
# print(colors)
# colors[1]=("Gold, Silver")
# print(colors)
# colors[0:3]=("Orange")
# print(colors)

# 5 Build the time table

# subjects = ["English","Maths"]
# subjects.append("Physics")
# print(subjects)
# subjects.insert(1,"Urdu")
# print(subjects)
# subjects.extend(("Chemistry","Biology"))
# print(subjects)
# subjects.extend(["Computer"])
# print(len(subjects))
# print(subjects)

# items = ["pen", "pencil", "eraser", "pen", "ruler", "sharpener"]
# items.remove("pen")
# print(items)
# popped_item = items.pop(2)
# print(f"{popped_item}, {items}")
# popped = items.pop()
# print(f"{popped},{items}")
# del items[0]
# clear = items.clear()
# print(f"{items},{len(items)}")

# PART C Sort, count, copy and join
# 7  Sorting
# numbers = [42, 7, 19, 88, 3, 56]
# names = ["zara", "Ali", "bilal", "Hina"]
# numbers.sort()
# print(numbers)
# numbers.sort(reverse=True)
# print(numbers)
# names.sort()
# print(names)
# names.sort(key=str.lower)
# print(names)
# names.reverse()
# print(names)


# 8
# grades = ["A", "B", "A", "C", "B", "A", "D"]
# print(grades.count("A"))
# print(grades.count("B"))
# print(grades.count("F"))
# print(grades.index("B"))
# print(grades.index("C"))

# 9 


# 10 JOIN TWO LISTS
# a = [1,2,3]
# b =[4,5]
# c = a + b
# print(c)
# print(a)
# a.extend(b)
# print(a)

# 11 Days of the week
# days = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
# print(len(days))
# print(type(days))
# print(days[0])
# print(days[-1])
# print(days[1:5])
# print(days[-2:])
# print(days[0:3])
# print("Sat" in days )
# print("Holiday" in days)

# 12 The comma rule
# a1 = ("Pakistan")
# a2 = ("Pakistan",)
# print(type(a1))
# print(type(a2))
# list = ["Ali", "Sara"]
# list2 = tuple(list)
# print(f"{list2},{type(list2)}")


# 13 Update a price tuple
prices = (250, 400, 150)
# prices[0] = 300
# print(prices) # TypeError: 'tuple' object does not support item assignment

# 14 Unpacking
point = (3,7)
info = ("Ayesha", 21, "Lahore", "BSCS", 3.6)
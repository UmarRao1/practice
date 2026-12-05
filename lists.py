# cities = ["Lahore", "Karachi", "Multan", "Quetta", "Peshawar"] 
# print(cities[0])
# print(cities[-1])
# print(cities[1:4])
# print(cities[::-1])


#marks = [78, 92, 65, 88, 54] 
#total = marks[0]+ marks[1]+marks[2]+ marks[3]+marks[4]
#print(total)

#average = total/5
#print(average)

#total = 0
#highest = marks[0]
#lowest = marks[0]
#above_70 = 0


        
        
        
# list = ["bread", "milk", "eggs"]
# list.append("rice")

# list.insert(1,"sugar")

# list.remove("milk")

# pop_last_item = list.pop()
# print("popped: ",pop_last_item)
# print("final_list: ", list)

# even_num = [num for num in range(0,15) if num % 2 ==0]
# odd_num = [num for num in range(0,15) if num % 2 != 0]
# print(even_num)
# print(odd_num)


# r = [1, 2, 3, 4, 5] 
# r = r[2:]+ r[0:1]
# print(r)

# a = [1,2,3]
# b = a
# c = a.copy()
# a.append(4)
# print(a)
# print(b)
# print(c) # C will not cahnged because we makes c the copy of a and any change in original list will no effect its copy means c


# student = ("BSIT-12", "Sara", 88)
# roll_no = student[0]
# name = student[1]
# marks = student[2]
# print(f"'{roll_no}','{name}','{marks}'")

# student_list = list(student)
# student_list[2] = 95
# student = tuple(student_list)
# print(f"Updated_list: ", {student})

# student[2] = 95 # TypeError: 'tuple' object does not support item assignment

# votes = ("A", "B", "A", "C", "A", "B")
# print(f"A=",votes.count("A"))
# print(f"B=",votes.count("B"))
# print(f"C=",votes.count("C"))
# print(votes.index("C"))

scores = [45, 82, 67, 91, 73] 
for score in scores:
    max in score
scores()
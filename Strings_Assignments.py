# # TASK 1 Quotes
City = "Quetta"
print("Quetta")
print('Quetta')

print(" It's a sunny day in Lahore")
print(' Our teacher said "Well done".')


# # TASK 2 Variables and Multiline Strings
City = "Bahawalpur"
print(City)
address = '''House no 12
Street no 5 Model town
Bahawalpur'''
print(address)


# #PART B   Indexing, looping, length and checking
#  #TASK 3 INDEXING
word = "Pakistan"
print(word[0])
print(word[3])
print(word[-1])

# # TASK 4: Loop through a string
city = "Multan"
for city in "Multan":
     print(city)
    
# # TASK 5: Length
var = "Islamabad"
yar = "Minar e Pakistan" 
print(len(var))
print(len(yar)) # This will show the lenght of 16 instead of 14 because of empty spaces between the words which will also be counts as  

# # TASK 6: in and not in
sentence = "Python is easy and fun"
print("easy" in sentence)
print("hard" not in sentence)
if 'fun' in sentence:
    print("Yes, 'fun' is present.")
if 'boring' not in sentence:
    print("No, 'boring' is NOT present.")
    
# # PART C SLICING
# #TASK 7: SLice a city name
city = "Faisalabad" # F=[0], a=[1], i=[2], s=[3], a=[4], l=[5], a=[6], b=[7], a=[8], d=[9]
print(city[0:7])
print(city[0:3])
print(city[6:10])
print(city[6:9])
print(city[-1])

# #TASK 8: Slice a phone number
phone = "0300-1234567"
print(phone[0:4])
print(phone[5:])
print(phone[-3:])

# #Part D: Modify strings
# #TASK 9: upper(), lower() and strip()
s = " welcome to python class "
t = "PYTHON IS FUN"
print(s.strip())
print(s.upper())
print(t.lower())


# #TASK 10 Replace
line = "I live in Lahore"
print(line.replace("Lahore","Karachi"))
print(line) # it does not change the change the old words because we didn't use the replace method to modify this string

# #TASK 11
a = "Ali, Sara,Hamza"
b = "Lahore-Multan-Quetta"
print(a.split())
print(b.split())

# # Part E: Concatenation and f-strings
# # Task 12: Join strings with +
first = "Ayesha" 
last = " Khan!"
print(first + last)
print("Welcome, "+ first + last )

#Task 13: Fix the error
age = 20
# #print("Ayesha is "+ age) Traceback (most recent call last):
# #  File "c:\Users\FIREFLY LAPTOPS\OneDrive\Desktop\PSEB\Strings_Assignments.py", line 89, in <module>
# #    print("Ayesha is "+ age)
# #          ~~~~~~~~~~~~^~~~~
# #TypeError: can only concatenate str (not "int") to str 
print(f"Ayesha is " , age, " years old")

# Task 14: Shop bill with f-strings
price = 250
qty = 3
total = price * qty
print(f"Price: {price:.2f} PKR")
print(f"Total of three items:", total, "PKR" )

# Part F: Escape characters
# TASK 15:  Five escape characters
print("She said: \"Pakistan Zaindabad\"")
print("It\'s a holiday today.")
print("The path C:\\Users\\Ali")
print("Lahore\nKarachi")
print("Name:\tSara")

#Part G: String methods 
#Task 16: title() and capitalize()
m = "minar e pakistan"
q = "quetta"
i = "ISLAMABAD"
print(m.title())
print(q.title())
print(i.capitalize())

#Task 17: count() and find()
text = "banana bread"
print(text.count("a"))
print(text.find("bread"))
print(text.find("cake"))

#Task 18: startswith(), endswith(), isdigit() and isalpha()
city = "Bahawalpur"
print(city.startswith("Baha"))
print(city.endswith("pur"))
print("2026".isdigit())
print("20 26".isdigit())
print("Lahore".isalpha())
print("Lahore2026".isdigit())

# Task 19: join()
print("TASK 19")
cities = "Lahore","Multan","Quetta"
word ="Pakistan","Zindabad"
print("-".join(cities))
print(" ".join(word))


# Bonus challenge: Clean an email address Task 20
print("TASK 20")
# 1.
email = " Hamza.Ali@Gmail.com "
clean = email.strip().lower()
print(clean)
#2.
print("@" in clean)
# 3.
print(clean.endswith(".com") )
# 4.
at = clean.find("@")
print(at)
# 5. Slice clean from the start up to at to get the username.
username = clean[:at]
print(username)
# 6. Print the username with an f-string.
print(f"username:", username)

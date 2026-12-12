# Exercise 6: Day name 
# Take a number from 1 to 7 and print the day (1 = Monday … 7 = Sunday). Any other number prints “Invalid day”.

numb = int(input("Enter a number upto 7: "))

if numb == 1:
    print("Monday")
elif numb == 2:
    print("Tuesday")
elif numb == 3:
    print("Wednesday")
elif numb == 4:
    print("Thursday")
elif numb == 5:
    print("Friday")
elif numb == 6:
    print("Saturday")
elif numb == 7:
    print("Sunday")
else: 
    print("Invalid number")
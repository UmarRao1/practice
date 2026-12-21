#Q4. Even multiples of 7 
# Use a loop to go through the table of 7 (7 to 70) and print only the even results.
for i in range(1,11):
    result = 7 * i
    if result % 2 == 0:
        print(result)
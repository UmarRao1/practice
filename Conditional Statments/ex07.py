# Exercise 7: Shop discount 
# Take the bill amount and print the discount and the final amount.
bill = int(input("Enter amount: "))

if bill >= 5000 :
    discount = bill * 0.10
elif 2000 == bill <= 4999:
    discount = bill * 0.05
elif bill < 2000:
    discount = 0

final_amount = bill - discount

print("Discount: Rs", discount)
print("Pay: Rs", final_amount)
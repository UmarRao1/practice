# Exercise 2: Voting eligibility 
# Take a person’s age. At 18 or above, print “Eligible to vote”. Otherwise, print how many years are left.

age = int(input("Enter age: "))
age2 = 18 - age

if age >= 18:
    print("Eligible to vote.")
else:
    print(f"Not eligible, Wait for {age2} years")
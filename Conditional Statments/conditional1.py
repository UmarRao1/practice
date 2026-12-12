# Age group categorization
person_age = int(input("Enter your age : "))

if person_age < 13:
    print("You are a Child.")
elif person_age >= 13 and person_age <= 19:
    print("You are a teenager.")
elif person_age >= 20 and person_age <= 59:
    print("You are an adult")
else:
    print("You are a Senior")
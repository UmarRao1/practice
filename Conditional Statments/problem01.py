# Password strength checker
# Problem: Check if a password is weak, medium, or strong.
# criteria: <6 chars(Weak),6-10 chars("Medium"), >10 chars("Strong")

chars = str(input("Enter password: "))
length = len(chars)
if length < 6:
    print("Weak password!")
elif 6 <= length <= 10:
    print("Medium password.")
else:
    if length >= 10:
        print("Strong password.")

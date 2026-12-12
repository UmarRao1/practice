# Pet Food recommendation Problem:
# Type of food based on pet's species and age.(e.g., Dog: <2 years- puppy food, Cat: >5 years-Senior Cat food)

species = str(input("Enter pet's name: "))
age = int(input("Enter pet's age: "))

if species == "Dog" and age <= 2 :
    print("Puppy Food.")
elif species == "Dog" and age >= 3:
    print("Senior Puppy Food.")
elif species =="Cat" and age <= 2 :
    print("Cat food")
else:
    if species == "Cat" and age >= 3:
        print("Senior Cat food.") 
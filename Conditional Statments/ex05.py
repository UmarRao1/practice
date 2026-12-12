# Level 2: Think a little 
# Exercise 5: Weather advice

temperature = int(input("Enter temprature in celsius: "))

if temperature < 10:
    print("Cold, wear a jacket")
elif 10 <= temperature <= 25:
    print("Pleasant")
elif 26 <= temperature <= 35:
    print("Warm")
else:
    if temperature > 35:
        print("Very hot, Stay Hydrated.")

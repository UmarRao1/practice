# C3. make_profile(name, age, city="Bahawalpur") returns one line. Call it once with positional arguments and once with keyword arguments in a different order.
def make_profile(name, age, city="Bahawalpur"):
    return f"Name: {name}, Age: {age}, City: {city}"

print(make_profile("Ayesha", 20))
print(make_profile(city="Lahore", age=22, name="Bilal"))

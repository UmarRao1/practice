cart = ["apple", "banana", "cake", "orange"]
cart.append("guava")
cart.insert(1,"milk")
cart.remove("apple")
cart.pop(0)
print("Final List:",cart)

a = [5]
b = a
c = a.copy()
a.append(10)
print(a)
print(b)
print(c)

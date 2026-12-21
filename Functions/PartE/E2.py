# E2. Predict the output before you run it, then explain it in one line.
x = 10
def show():
    x = 5
    print("inside:", x)

show()
print("outside:", x)

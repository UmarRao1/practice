# D2. average(*marks) returns the average of any number of marks.
def average(*marks):
    return sum(marks) / len(marks)

print(average(80, 90, 70), average(55, 65))

# C5. student_card(name, roll, course="AI Web Engineering") returns a card line. Call it with keyword arguments only.
def student_card(name, roll, course="AI Web Engineering"):
    return f"{roll} | {name} | {course}"

print(student_card(roll=101, name="Zainab"))

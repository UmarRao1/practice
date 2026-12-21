# B6. grade(marks) returns A (80+), B (70–79), C (60–69), D (50–59) or F (below 50).
def grade(marks):
    if marks >= 80:
        return "A"
    elif 70 <= marks == 79:
        return "B"
    elif 60 <= marks == 69:
        return "C"
    elif 50 <= marks == 59:
        return "D"
    else:
        return "F"
    
print(grade(90),grade(20), grade(59))
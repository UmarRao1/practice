# G5. Report card. report_card(name, *marks) returns total, average (one decimal place) and grade. Reuse your grade() from B6.
def grade(avg):
    if avg >= 80:
        return "A"
    elif avg >= 70:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"

def report_card(name, *marks):
    total = sum(marks)
    avg = total / len(marks)
    letter_grade = grade(avg)
    return f"{name}: total {total}, average {avg:.1f}, grade {letter_grade}"

print(report_card("Ayesha", 78, 85, 92))
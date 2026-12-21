# G3. Password checker. check_password(p) returns the first problem it finds: shorter than 8 characters, no digit, or no capital letter. Otherwise Strong .
def has_digit(text):
    return any(char.isdigit() for char in text)

def has_upper(text):
    return any(char.isupper() for char in text)

def check_password(p):
    if len(p) < 8:
        return "Weak: too short"
    if not has_digit(p):
        return "Weak: add a number"
    if not has_upper(p):
        return "Weak: add a capital letter"
    return "Strong"

print(check_password("abc"))
print(check_password("abcdefgh"))
print(check_password("abcdefg1"))
print(check_password("Rohi2026x"))
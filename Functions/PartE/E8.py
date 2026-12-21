# E8. Sort students = [("Ali", 72), ("Sara", 91), ("Hamza", 65)] by marks, highest first, using sorted() with a lambda as key .
students = [("Ali", 72), ("Sara", 91), ("Hamza", 65)]
ranked = sorted(students, key=lambda s: s[1], reverse=True)
print(ranked)
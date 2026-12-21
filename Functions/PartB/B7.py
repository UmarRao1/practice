# B7. count_vowels(text) returns how many vowels (a, e, i, o, u) the text has, capital or small.
def count_vowels(text):
    count = 0
    for char in text:
        if char  in "aeiouAEIOU":
            count += 1
    return count
    
print(count_vowels("Bahawalpur,Islamabad"))
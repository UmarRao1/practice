# B11. is_palindrome(word) returns True if the word reads the same backwards, ignoring capital letters.
def is_palindrome(word):
    clean_word = word.lower()
    return clean_word == clean_word[::-1]

print(is_palindrome("Madam"), is_palindrome("Python"))
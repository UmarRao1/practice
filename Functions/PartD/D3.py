# D3. longest_word(*words) returns the longest word.
def longest_word(*words):
    longest = words[0]
    for word in words:
        if len(word) > len(longest):
            longest = word
    return longest

print(longest_word("tea", "programming", "code"))
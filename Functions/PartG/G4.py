# G4. Word counter. word_count(sentence) returns a dictionary of how many times each word appears, ignoring capital letters.
def word_count(sentence):
    counts = {}
    for word in sentence.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts

print(word_count("the cat and the dog and the bird"))
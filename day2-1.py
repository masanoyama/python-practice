def count_words(charlist):
    word_count = {}
    for char in charlist:
        if char in word_count:
            word_count[char] += 1
        else:
            word_count[char] = 1
    return word_count

print(count_words(["a", "b", "a"]))  # {'a': 2, 'b': 1}
def count_words(words):
    # ここを書く
    tmp_dict = {}
    for i in words:
        tmp_dict[i] = tmp_dict.get(i, 0) + 1
    return tmp_dict

print(count_words(["a", "b", "a"]))  # {'a': 2, 'b': 1}
print(count_words([]))               # {}
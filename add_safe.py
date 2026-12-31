def add_safe(items, x):
    return items + [x]

a = [1, 2]
print(add_safe(a, 3))  # [1, 2, 3] になってほしい
print(a)               # [1, 2] のままになってほしい
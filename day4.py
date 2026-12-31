def f(x):
    if x > 0:
        return "plus"

print(f(5))
print(f(-1))
print(f(-1) is None)

def to_int(s):
    try:
        return int(s)
    except ValueError:
        return None

print(to_int("42"))
print(to_int("abc"))
print(int("abc"))
print("ここまで来る？")
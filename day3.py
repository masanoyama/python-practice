a = [1, 2]
b = a + [3]
print(a, b)

c = {"ERROR": 1}
print(c.get("INFO", 0))
c["INFO"] = c.get("INFO", 0) + 1
print(c)
print("WARN" in c)
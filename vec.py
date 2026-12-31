# 事前に一度だけ: pip install numpy
import numpy as np

def cos_sim(x, y):
    return (x @ y) / (np.linalg.norm(x) * np.linalg.norm(y))

a = np.array([3, 4])
b = np.array([4, 3])
c = np.array([-4, 3])

print(a + b)          # 足し算
print(np.linalg.norm(a))  # 長さ
print(a @ b)          # 内積
print(cos_sim(a, b))
print(cos_sim(a, c))
print(cos_sim(a, -a)) # 逆向き

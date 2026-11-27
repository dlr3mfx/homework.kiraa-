# import random

# a = [random.randint(-20, 20) for i in range(19)]

# print(a)

# m = max(a)

# i = 0
# while i < len(a):
#     if a[i] % 2 == 0:
#         a[i] = m
#     i += 1

# print("Максимум:", m)
# print("Новый массив:", a)
 
 
 
# import random

# a = [random.randint(-100, 100) / 10 for i in range(12)]

# print(a)

# s = 0
# k = 0

# for x in a:
#     if x < a[-1]:
#         s += x
#         k += 1

# print("Количество:", k)
# print("Сумма:", round(s, 1))
 
 
 
 
# import random

# a = [random.randint(1, 20) for i in range(10)]
# b = [random.randint(1, 20) for i in range(10)]
# c = []

# i = 0
# while i < 10:
#     c.append(a[i + 1])
#     c.append(b[i])
#     i += 2

# print("Первый массив:", a)
# print("Второй массив:", b)
# print("Новый массив:", c)


import random

a = [random.randint(-20, 20) for i in range(19)]

print(a)

m = max(a)

for i in range(len(a)):
    if a[i] % 2 == 0:
        a[i] = m

print("Максимум:", m)
print("Новый массив:", a)
 
 
 
 
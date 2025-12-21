import math
#Вариант 1
x = float(input("Введите x: "))
y = float(input("Введите y: "))

first_part = (8 + abs(x - y) + 1) ** (1/3)
second_part = x**2 + y**2 + 2
third_part = math.exp(abs(x - y))  

u = (first_part / second_part) - third_part
print(f"u = {u}")

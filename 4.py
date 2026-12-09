import math

x = float(input("Введите длину палки x: "))
y_start = float(input("Введите начальное расстояние y: "))
y_end = float(input("Введите конечное расстояние y: "))
h = float(input("Введите шаг h: "))

if x <= 0 or h <= 0 or y_start < 0 or y_end < y_start:
    print("Некорректные данные")
    raise SystemExit

print("Результаты:")
steps = math.floor((y_end - y_start) / h + 1e-9) + 1

for i in range(steps):
    y = y_start + i * h

    if y <= x + 1e-9:
        alpha = math.degrees(math.acos(min(1, y / x)))
        print("При y =", round(y, 2), "угол alpha =", round(alpha, 2))
    else:
        print("При y =", round(y, 2), "палка не достает до стены")

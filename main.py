print("# Сложение")
try:
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))
    print("Результат сложения:", a + b)
except ValueError:
    print("Ошибка: нужно вводить только числа.")

print("\n# Вычитание")
try:
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))
    print("Результат вычитания:", a - b)
except ValueError:
    print("Ошибка: нужно вводить только числа.")

print("\n# Умножение")
try:
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))
    print("Результат умножения:", a * b)
except ValueError:
    print("Ошибка: нужно вводить только числа.")

print("\n# Деление")
try:
    a = float(input("Введите первое число: "))
    b = float(input("Введите второе число: "))
    print("Результат деления:", a / b)
except ValueError:
    print("Ошибка: нужно вводить только числа.")
except ZeroDivisionError:
    print("Ошибка: деление на ноль недопустимо.")
finally:
    print("Программа завершена.")
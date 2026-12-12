# =========================================================
# Тема: Функции
# =========================================================

# 1. Функция hello(name) — принимает имя и выводит: Привет, <name>!
def hello(name):
    print(f"Привет, {name}!")


# 2. Функция square(number) — принимает число и выводит его квадрат
def square(number):
    print(number ** 2)


# 3. Функция add(a, b) — выводит сумму двух чисел
def add(a, b):
    print(a + b)


# 4. Функция check_password — проверяет пароль и выводит "верно" или "неверно"
def check_password(password, correct_password="secret123"):
    if password == correct_password:
        print("верно")
    else:
        print("неверно")


# 5. Функция square_perimeter(side) — возвращает периметр квадрата
def square_perimeter(side):
    return 4 * side


# 6. Функция, которая выводит N звёзд (*) в ряд; число N задаёт пользователь
def print_stars(n=None):
    if n is None:
        n = int(input("Введите количество звёзд: "))
    print("*" * max(0, n))


# 7. Функция check_number(number) — возвращает "Положительное", "Отрицательное" или "Ноль"
def check_number(number):
    if number > 0:
        return "Положительное"
    elif number < 0:
        return "Отрицательное"
    else:
        return "Ноль"


if __name__ == "__main__":
    hello("Тимофей")
    square(5)
    add(3, 7)
    check_password("secret123")
    check_password("1234")
    print("Периметр квадрата:", square_perimeter(6))
    print_stars(5)
    print("Проверка числа:", check_number(10))
    print("Проверка числа:", check_number(-3))
    print("Проверка числа:", check_number(0))

import ex3
import samost_1
import samost_2


MENU = {
    1: "НОД двух чисел",
    2: "НОК двух чисел",
    3: "проверка совершенства числа",
    4: "площадь круга",
    5: "площадь прямоугольника",
    6: "площадь треугольника",
    7: "возвести в степень",
    8: "выйти"
}


def show_menu():
    for key, value in MENU.items():
        print(f"{key}: {value}")


while True:
    show_menu()

    try:
        choice = int(input("введите выбор: "))
    except ValueError:
        print("Не правильно")
        continue

    if choice < 1 or choice > 8:
        print("такого номера нет")
        continue

    if choice == 8:
        print("Выход.")
        break

    try:
        if choice == 1:
            a = int(input("a: "))
            b = int(input("b: "))
            print("НОД:", ex3.gcd(a, b))

        elif choice == 2:
            a = int(input("a: "))
            b = int(input("b: "))
            print("НОК:", ex3.lcm(a, b))

        elif choice == 3:
            a = int(input("число: "))
            print("Совершенное:", ex3.is_perfect(a))

        elif choice == 4:
            res = samost_1.area_of_circle()
            if res is False:
                print("Некорректный радиус")
            else:
                print("Площадь круга:", res)

        elif choice == 5:
            res = samost_1.area_of_rectangle()
            if res is False:
                print("Некорректные стороны")
            else:
                print("Площадь прямоугольника:", res)

        elif choice == 6:
            res = samost_1.area_of_triangle()
            if res is False:
                print("Некорректные стороны")
            else:
                print("Площадь треугольника:", res)

        elif choice == 7:
            a = int(input("число: "))
            b = int(input("степень: "))
            res = samost_2.power(a, b)
            if res is False:
                print("Некорректные аргументы")
            else:
                print("Результат:", res)

    except Exception as e:
        print("что-то пошло не так:", e)
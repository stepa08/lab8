"""модуль geometry"""

numPi = 3.14


def area_of_circle():
    """площаль круга"""
    try:
        radius = float(input("Введите радиус: "))
        if radius < 0:
            return False
        return round(numPi * radius**2, 4)
    except:
        return False # возврашаем False если что-то не то

    
def area_of_rectangle():
    """площадь прямоугольника"""
    try:
        a = float(input("Введите сторону a: "))
        b = float(input("Введите сторону b: "))
        if a < 0 and b < 0: 
            return False
        return round(a * b, 4)
    except:
        return False # возврашаем False если что-то не то


def area_of_triangle():
    """площадь треугольника (формула Герона)"""
    try:
        a = float(input("Введите сторону a: "))
        b = float(input("Введите сторону b: "))
        c = float(input("Введите сторону c: "))
        if a >= b + c or b >= a + c or c >= a + b:
            return False
        p = (a + b + c) / 2
        return round((p*(p - a)*(p - b)*(p - c))**0.5, 4)
    except:
        return False # возврашаем False если что-то не то



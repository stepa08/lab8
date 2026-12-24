def is_prime(n: int) -> bool:
    """проверяет является ил число n простым"""
    if n < 2: # числа меньше нуля, ноль и один - не простые
        return False
    for i in range(2, int(n ** 0.5) + 1): # находим делители от 2 до корня из числа
        if n % i == 0: # возвращаем False при хоть одном делителе
            return False 
    return True

# проверка
for num in range(1, 20):
    if is_prime(num):
        print(num, end= " ")
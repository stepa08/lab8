def power(num, exp):
    if type(exp) is not int or type(num) is not int: # проверка типа данных
        return False

    if exp == 0: # если степень = 0, люьбое число = 1
        return 1

    if exp < 0: # отдельный случай при степени < 0
        if num == 0: # исключительный случай при степени < 0 и числу = 0
            return False
        return 1 / power(num, -exp)

    return num * power(num, exp - 1)

print(power(6, 6))
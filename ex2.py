def factorial(n):
    if type(n) is not int:  # Проверка типа данных
        return False
    if n == 1:  # Базовый случай
        return 1
    return n * factorial(n - 1) # Рекурсия

print(factorial(5))
print(factorial("abc"))

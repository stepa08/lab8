"""Модуль математических функций"""


def gcd(a: int, b:int) -> int:
    """НОД двух чисел"""
    while b != 0: # пока остаток не ноль
        a, b = b, a % b # алгоритм Евклида
    return a


def lcm(a: int, b:int) -> int:
    """НОК двух чисел"""
    return abs(a*b) // gcd(a, b) # формула через НОД


def is_perfect(n: int) -> bool:
    """проверяет является ли число совершенным"""
    if n < 2: # числа меньше 2 не совершенные
        return False
    divisors_sum = sum(i for i in range(1, n) if n % i == 0) # сумма делителей
    return divisors_sum == n # сравниваем с числом


print(gcd(120, 546))
print(lcm(120, 546))
print(is_perfect(120))
print(is_perfect(6))
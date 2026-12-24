def sum_recursion(n):
    n = abs(n)
    if type(n) is not int:
        return False
    if n < 10: 
        return n
    return n % 10 + sum_recursion(n // 10)


def reverse_string(s: str) -> str:
    """переворот строки"""
    if len(s) <= 1:
        return s
    return reverse_string(s[1:]) + s[0]


def palindrom(s: str) -> bool:
    """проверка палиндрома"""
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return palindrom(s[1:-1])


def binary_search(arr, target, low=0, high=None):
    """бинарный поиск"""
    if high is None:
        high = len(arr) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search(arr, target, mid + 1, high) 
    else:
        return binary_search(arr, target, low, mid - 1)


print(sum_recursion(12345))
print(reverse_string("Python"))
print(palindrom("racecar"))
print(binary_search([1, 2, 3, 4, 5], 3))       
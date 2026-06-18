from typing import Callable


def apply_operation(x: int, y: int, operation: callable[[int, int], int]) -> int:
    return operation(x, y)


def add(a: int, b: int) -> int:
    return a + b


def multiply(a: int, b: int) -> int:
    return a * b


result1 = apply_operation(5, 3, add)
result2 = apply_operation(6, 3, multiply)

print(result1)
print(result2)

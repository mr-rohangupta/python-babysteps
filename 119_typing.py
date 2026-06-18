from typing import Optional


def calculate_square_area(side_length: int) -> int:
    return side_length * 2


def calculate_circle_area(radius: float) -> float:
    return 3.14 * radius * radius


def greet(name: str) -> str:
    return f"Hello , {name}"


def is_adult(age: int) -> bool:
    return age >= 18


def no_return_example() -> None:
    print("This function does not return anything")


def safe_divide(x: int, y: Optional[int]) -> Optional[float]:
    if y is None or y == 0:
        return None
    else:
        return x / y


print(safe_divide(10, 2))

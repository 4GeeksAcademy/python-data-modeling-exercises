def add_tax(price: float, rate: float) -> float:
    return price + price * rate


def format_name(first_name: str, last_name: str) -> str:
    return f"{last_name}, {first_name}"


def is_adult(age: int) -> bool:
    return age >= 18


def show_line(length: int) -> None:
    print("-" * length)


show_line(12)
print(format_name("Ana", "Torres"))
print(add_tax(50.0, 0.1))
print(is_adult(17))

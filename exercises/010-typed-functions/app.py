def add_tax(price, rate):
    return price + price * rate


def format_name(first_name, last_name):
    return f"{last_name}, {first_name}"


def is_adult(age):
    return age >= 18


def show_line(length):
    print("-" * length)


show_line(12)
print(format_name("Ana", "Torres"))
print(add_tax(50.0, 0.1))
print(is_adult(17))

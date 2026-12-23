from dataclasses import dataclass


@dataclass
class CartItem:
    name: str
    price: float
    quantity: int = 1

    def subtotal(self):
        return self.price * self.quantity


class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_item(self, name, price, quantity=1):
        if name in self.items:
            self.items[name].quantity += quantity
        else:
            self.items[name] = CartItem(name, price, quantity)

    def remove_item(self, name):
        if name not in self.items:
            return False
        self.items.pop(name)
        return True

    def count_units(self):
        units = 0
        for item in self.items.values():
            units += item.quantity
        return units

    def total(self):
        total = 0
        for item in self.items.values():
            total += item.subtotal()
        return round(total, 2)


cart = ShoppingCart()
cart.add_item("apple", 0.5, 4)
cart.add_item("bread", 2.25)
cart.add_item("apple", 0.5, 2)
print(cart.items["apple"])  # CartItem(name='apple', price=0.5, quantity=6)
print(cart.count_units())  # 7
print(cart.total())  # 5.25
print(cart.remove_item("bread"))  # True
print(cart.remove_item("cheese"))  # False

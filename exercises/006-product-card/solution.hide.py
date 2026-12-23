from dataclasses import dataclass


@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0

    def total_value(self):
        return self.price * self.quantity


lamp = Product("Lamp", 24.5, 2)
print(lamp)  # Product(name='Lamp', price=24.5, quantity=2)
print(lamp.total_value())  # 49.0

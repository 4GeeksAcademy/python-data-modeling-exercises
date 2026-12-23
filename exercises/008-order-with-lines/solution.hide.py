from dataclasses import dataclass, field


@dataclass
class OrderLine:
    product: str
    price: float
    quantity: int

    def subtotal(self):
        return self.price * self.quantity


@dataclass
class Order:
    customer: str
    lines: list = field(default_factory=list)

    def add_line(self, line):
        self.lines.append(line)

    def total(self):
        total = 0
        for line in self.lines:
            total += line.subtotal()
        return total


order = Order("Ana")
order.add_line(OrderLine("Notebook", 3.5, 2))
order.add_line(OrderLine("Pen", 1.0, 4))
print(order.total())  # 11.0
print(len(order.lines))  # 2

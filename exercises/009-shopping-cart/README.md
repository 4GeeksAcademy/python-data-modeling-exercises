# `009` Shopping Cart

Your cart has to answer three questions: how many units there are, how much it costs, and whether it could remove a product.

You decide what is inside, but the rest of the program only uses the methods.

## 📝 Instructions:

1. Create a dataclass `CartItem` with `name` (`str`), `price` (`float`) and `quantity` (`int`, `1` by default), and a method `subtotal()`.

2. Create a class `ShoppingCart` with an attribute `items`: a dictionary that starts empty. The key is the name of the product, and the value is its `CartItem`.

3. Add these methods to `ShoppingCart`:

| Method | What it does |
| ------ | ------------ |
| `add_item(name, price, quantity=1)` | adds the product. If it's already in the cart, it only increases its quantity |
| `remove_item(name)` | removes the product and returns `True`. If it isn't there, it changes nothing and returns `False` |
| `count_units()` | returns the sum of all the quantities |
| `total()` | returns the sum of all the subtotals, rounded to 2 decimals |

## 📎 Example:

```py
cart = ShoppingCart()
cart.add_item("apple", 0.5, 4)
cart.add_item("bread", 2.25)
cart.add_item("apple", 0.5, 2)

print(cart.items["apple"])  # CartItem(name='apple', price=0.5, quantity=6)
print(cart.count_units())  # 7
print(cart.total())  # 5.25
print(cart.remove_item("bread"))  # True
print(cart.remove_item("cheese"))  # False
```

## 💡 Hints:

+ `if name in self.items:` tells you if the product is already in the cart.

+ `self.items[name].quantity += quantity` changes the item that is there.

+ `self.items.pop(name)` removes a key from the dictionary. Check first that it's there.

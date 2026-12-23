# `004` Water Tank

The attributes of an object are its **state**, and its methods change it. A good class also protects its state: a tank can't have more water than its capacity, or less than zero.

If the rule is inside the class, you write it **once**. The rest of the program can't forget it.

## 📝 Instructions:

1. Create a class called `WaterTank`. It receives the `capacity` in liters, and it has another attribute, `level`, which starts at `0`.

2. `fill(liters)` adds water. If it doesn't fit, the tank is full and the rest is lost. It returns nothing.

3. `use(liters)` takes out water and returns how many liters it **really** took out. If there isn't enough, it takes out what is left.

4. The two methods always receive a positive number.

## 📎 Example:

```py
tank = WaterTank(100)
tank.fill(70)
tank.fill(50)
print(tank.level)  # 100
print(tank.use(30))  # 30
print(tank.use(90))  # 70
print(tank.level)  # 0
```

## 💡 Hints:

+ The person who creates the tank doesn't give the level. In `__init__` you write `self.level = 0`.

+ In `use`, first decide how many liters you can take out, then subtract them, and then return them.

class WaterTank:
    def __init__(self, capacity):
        self.capacity = capacity
        self.level = 0

    def fill(self, liters):
        self.level += liters
        if self.level > self.capacity:
            self.level = self.capacity

    def use(self, liters):
        if liters > self.level:
            liters = self.level
        self.level -= liters
        return liters


tank = WaterTank(100)
tank.fill(70)
tank.fill(50)
print(tank.level)  # 100
print(tank.use(30))  # 30
print(tank.use(90))  # 70
print(tank.level)  # 0

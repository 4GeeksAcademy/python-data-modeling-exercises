# `004` Depósito de agua

Los atributos de un objeto son su **estado**, y sus métodos lo cambian. Una buena clase también protege su estado: un depósito no puede tener más agua que su capacidad, ni menos que cero.

Si la regla está dentro de la clase, la escribes **una sola vez**. El resto del programa no puede olvidarla.

## 📝 Instrucciones:

1. Crea una clase llamada `WaterTank`. Recibe la `capacity` en litros y tiene otro atributo, `level`, que empieza en `0`.

2. `fill(liters)` añade agua. Si no cabe, el depósito queda lleno y el resto se pierde. No retorna nada.

3. `use(liters)` saca agua y retorna cuántos litros sacó **de verdad**. Si no hay suficiente, saca lo que queda.

4. Los dos métodos siempre reciben un número positivo.

## 📎 Ejemplo:

```py
tank = WaterTank(100)
tank.fill(70)
tank.fill(50)
print(tank.level)  # 100
print(tank.use(30))  # 30
print(tank.use(90))  # 70
print(tank.level)  # 0
```

## 💡 Pistas:

+ Quien crea el depósito no da el nivel. En `__init__` escribes `self.level = 0`.

+ En `use`, primero decide cuántos litros puedes sacar, después réstalos y después retórnalos.

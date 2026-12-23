# `002` Un punto legible

Si imprimes un objeto, Python no sabe qué mostrar y ves algo como `<__main__.Point object at 0x7f3a...>`. Eso no te ayuda a encontrar un error.

`__repr__` es un método especial que retorna el texto del objeto. Python lo llama cuando imprimes el objeto, y también cuando el objeto está dentro de una lista.

```py
class Coin:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Coin({self.value})"


print([Coin(1), Coin(2)])  # [Coin(1), Coin(2)]
```

Un buen texto se parece al código que escribirías para crear el objeto.

## 📝 Instrucciones:

1. Haz clic en **Run** y mira lo que imprime el programa.

2. Añade un método `__repr__` a la clase `Point`. Retorna `Point(x, y)`, con los valores de ese punto.

## 📎 Resultado esperado:

```text
Point(1, 2)
[Point(0, 0), Point(-3, 5)]
```

## 💡 Pista:

+ `__repr__` tiene dos guiones bajos a cada lado. **Retorna** el texto, no lo imprime.

# `010` Funciones con tipos

Este código funciona, pero tienes que leer cada función para saber qué darle. ¿`rate` es 21 o 0.21? ¿`format_name` retorna un texto o lo imprime?

Los **type hints** responden a parte de esas preguntas en la primera línea de la función:

```py
def repeat(text: str, times: int) -> str:
    return text * times
```

`text` es un texto, `times` es un número entero y la función retorna un texto. Python no comprueba los tipos al ejecutar el programa: ayudan a quien lee el código y al editor, que te avisa de los errores.

## 📝 Instrucciones:

Añade type hints a los parámetros y al valor de retorno de las cuatro funciones. No cambies lo que hacen.

| Función | Recibe | Retorna |
| ------- | ------ | ------- |
| `add_tax` | un precio y una tasa, con decimales | un número con decimales |
| `format_name` | dos textos | un texto |
| `is_adult` | un número entero | `True` o `False` |
| `show_line` | un número entero | nada, solo imprime |

## 💡 Pistas:

+ Los tipos que necesitas son `str`, `int`, `float` y `bool`.

+ Una función que no retorna nada se escribe con `-> None`.

# `011` Colecciones con tipos

`list` dice que algo es una lista, pero ¿una lista de qué? Puedes decirlo entre corchetes:

| Tipo | Significado |
| ---- | ----------- |
| `list[str]` | una lista de textos |
| `dict[str, int]` | un diccionario con textos como claves y números enteros como valores |
| `str \| None` | un texto, o `None` cuando no hay nada que retornar |

El último es muy útil: avisa a quien llama a la función de que puede recibir `None` y de que tiene que comprobarlo.

## 📝 Instrucciones:

Añade type hints a los parámetros y al valor de retorno de las tres funciones. No cambies lo que hacen.

| Función | Recibe | Retorna |
| ------- | ------ | ------- |
| `count_words` | una lista de textos | un diccionario con cada palabra y cuántas veces aparece |
| `total_price` | un diccionario con nombres de productos y precios con decimales | un número con decimales |
| `find_long_word` | una lista de textos y un número entero | un texto, o `None` si no hay ninguno |

## 💡 Pista:

+ En el diccionario, el tipo de la clave va primero y después el tipo del valor.

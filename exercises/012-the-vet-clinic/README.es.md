# `012` La clínica veterinaria

En un proyecto real nadie te dice qué clases escribir. Alguien describe un problema y tú decides.

Esto es lo que te cuenta la dirección de una clínica veterinaria:

> "Guardamos el **nombre** y el **teléfono** de cada dueño. Un dueño puede traer varias mascotas.
>
> De cada mascota necesito su **nombre**, su **especie** y todas sus visitas.
>
> De cada visita apunto la **fecha**, el **motivo** y el **coste**.
>
> Cuando un dueño llama, siempre me pregunta lo mismo: ¿cuánto he gastado en total, con todas mis mascotas?"

Los sustantivos que tienen datos propios suelen ser clases: **dueño**, **mascota** y **visita**. El resto de sustantivos son sus datos. "Un dueño puede traer varias mascotas" es una **relación**: cada dueño tiene una lista de mascotas.

## 📝 Instrucciones:

1. En papel, dibuja una caja para cada clase con sus datos, y líneas entre las cajas que están relacionadas.

2. Escribe las tres clases. Puedes usar `@dataclass` o `__init__`.

| Clase | Se crea con | Métodos |
| ----- | ----------- | ------- |
| `Visit` | `date`, `reason`, `cost` | |
| `Pet` | `name`, `species` | `add_visit(visit)` |
| `Owner` | `name`, `phone` | `add_pet(pet)` y `total_spent()` |

3. Cada mascota guarda sus visitas en una lista llamada `visits`, vacía al principio. Cada dueño guarda sus mascotas en una lista llamada `pets`, también vacía al principio.

4. `total_spent()` retorna el coste de todas las visitas de todas las mascotas del dueño.

## 📎 Ejemplo:

```py
owner = Owner("Ana", "555-0101")
luna = Pet("Luna", "cat")
owner.add_pet(luna)
luna.add_visit(Visit("2026-03-02", "vaccine", 30))
luna.add_visit(Visit("2026-04-10", "checkup", 25))

print(owner.total_spent())  # 55
```

## 💡 Pistas:

+ Con `__init__`, crea la lista vacía dentro: `self.visits = []`.

+ Con `@dataclass`, una lista vacía se escribe `visits: list = field(default_factory=list)`, y `field` se importa de `dataclasses`. Así, cada mascota tiene su propia lista.

+ Para el total necesitas un bucle para las mascotas y otro para las visitas de cada mascota.

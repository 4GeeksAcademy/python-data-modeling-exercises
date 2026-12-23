# `007` Agenda de contactos

Este programa guarda cada contacto en un diccionario. Funciona, pero tiene un problema: si escribes `contact["phnoe"]` por error, o un contacto no tiene teléfono, no te enteras hasta que el programa se detiene con un error.

Una **dataclass** dice desde el principio qué datos tiene un contacto y el tipo de cada uno.

## 📝 Instrucciones:

1. Haz clic en **Run** y mira el resultado. Debe ser el mismo cuando termines.

2. Crea una dataclass llamada `Contact` con tres campos: `name`, `city` y `phone`. Son textos, y `phone` es `""` por defecto.

3. Completa `create_contacts(data)`: recibe la lista de diccionarios y retorna una lista de objetos `Contact`.

4. Cambia `names_in_city(contacts, city)` para que funcione con objetos. En un objeto se escribe `contact.city`, no `contact["city"]`.

5. Al final del programa, pasa los objetos a `names_in_city`, en lugar de los diccionarios.

## 📎 Ejemplo:

```py
contacts = create_contacts([{"name": "Eva", "city": "Quito"}])
print(contacts[0])  # Contact(name='Eva', city='Quito', phone='')
```

## 💡 Pistas:

+ Escribe `@dataclass` en la línea de encima de `class Contact:`.

+ En una dataclass, los campos con valor por defecto van al final.

+ `item.get("phone", "")` te da `""` cuando un diccionario no tiene teléfono.

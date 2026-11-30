# Conjuntos (Sets) en Python

## Definición y funcionamiento

Un conjunto guarda elementos únicos, como una caja que rechaza tarjetas repetidas.
El orden de recorrido no es una propiedad que debas usar como criterio de
ordenación. Los elementos deben ser hashables y conservar su hash mientras se
almacenan. El `set` de Python es una tabla hash; el [conjunto educativo](../conjuntos.py)
utiliza cubetas con listas para resolver colisiones y guarda solo enteros.
Cada cubeta contiene referencias a los objetos, no necesariamente datos contiguos.

## Operaciones y complejidad

Para `n` elementos, hash y comparación de costo constante y buena distribución:

| Operación | Descripción | Promedio | Peor caso | Espacio auxiliar |
|---|---|---:|---:|---:|
| `len` | Número de elementos | O(1) | O(1) | O(1) |
| `in` | Buscar en una cubeta | O(1) | O(n) | O(1) |
| `add` | Insertar sin duplicados | O(1) amortizado | O(n) | O(n) si redimensiona |
| `remove` | Eliminar o lanzar `KeyError` | O(1) | O(n) | O(1) |
| Redimensionar | Duplicar cubetas y redistribuir | O(n) | O(n) | O(n) |

El costo del hash de un objeto grande también debe tenerse en cuenta. Si muchas
claves caen en la misma cubeta, se busca secuencialmente.

## Paso a paso y casos borde

1. **Buscar:** calcula `hash(valor) % capacidad` y compara los elementos de la cubeta.
2. **Añadir:** primero comprueba si ya existe; si existe devuelve `False`. Si
   la carga superaría 75 %, duplica las cubetas y redistribuye los elementos.
3. **Eliminar:** busca el elemento, lo retira y disminuye el tamaño; si no está,
   lanza `KeyError`. El cero y los negativos son valores válidos.
4. **Operaciones entre conjuntos:** unión reúne los valores de ambos, intersección
   conserva los presentes en ambos y diferencia conserva los que solo están en uno.
   En Python se escriben `a | b`, `a & b` y `a - b`.

```python
a = {1, 2}
b = {2, 3}
assert a & b == {2}
assert a | b == {1, 2, 3}
```

## Cuándo usar y cuándo evitar

Úsalo para detectar duplicados y consultas de pertenencia frecuentes. Si
necesitas conservar duplicados usa una lista o un contador; si requieres pares
clave-valor usa `dict`, y si necesitas orden explícito usa una lista ordenada.

## Representación visual

Como una caja que rechaza tarjetas repetidas, el conjunto conserva un solo
ejemplar de cada valor. En el conjunto educativo, valores con el mismo índice
comparten una cubeta:

```text
capacidad = 8; índice = hash(valor) % 8
1  -> cubeta 1: [1]
9  -> cubeta 1: [1, 9]   <- colisión, se comparan ambos valores
1  -> cubeta 1: [1, 9]   <- duplicado, no se añade
```

## Trampas comunes y casos borde

- **Esperar duplicados:** `set` conserva valores únicos; usa una lista o
  `collections.Counter` si importan las repeticiones.
- **Añadir objetos no hashables:** una lista no puede ser elemento de un
  `set`; usa una tupla si sus componentes también son hashables.
- **Depender del orden de iteración:** no lo uses como orden de presentación;
  aplica `sorted` cuando necesites un orden explícito.
- **Eliminar un valor ausente:** `remove` lanza `KeyError`; comprueba su
  presencia o usa `discard` en el `set` integrado.

## Aplicaciones en la vida real y sistemas

- Deduplicar identificadores recibidos desde varias fuentes.
- Registrar páginas o nodos ya visitados durante una búsqueda.
- Comparar permisos requeridos y permisos disponibles mediante intersección.

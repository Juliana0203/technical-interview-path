# Búsqueda binaria (Binary Search) en Python

**Idea central:** La búsqueda binaria descarta mitades de una secuencia ordenada
para encontrar un valor. En Python tarda O(log n) en el peor caso con acceso
por índice y usa O(1) de espacio auxiliar en la versión iterativa.

La **Búsqueda Binaria** es uno de los algoritmos más eficientes y elegantes en ciencias de la computación. Permite encontrar la posición de un valor objetivo dentro de un **arreglo previamente ordenado**.

---

## Cómo funciona la búsqueda binaria en Python

A diferencia de una búsqueda lineal (que revisa elemento por elemento en tiempo $O(N)$), la búsqueda binaria aplica el principio de **"Divide y Vencerás"**:
1. Se establecen dos punteros: `izquierda` (al principio del array) y `derecha` (al final).
2. Se calcula el elemento del **medio**: `medio = (izquierda + derecha) // 2`.
3. Se compara el valor del medio con el `objetivo`:
   * Si coinciden, ¡lo encontramos! Retornamos su índice.
   * Si el objetivo es **menor** que el elemento del medio, descartamos toda la mitad derecha moviendo `derecha = medio - 1`.
   * Si el objetivo es **mayor**, descartamos toda la mitad izquierda moviendo `izquierda = medio + 1`.
4. El proceso se repite dividiendo el espacio de búsqueda a la mitad en cada paso hasta encontrar el elemento o cruzar los punteros.

---

## Complejidad temporal y espacial de la búsqueda binaria en Python

* **Complejidad Temporal:** $O(\log N)$ — Como el espacio de búsqueda se reduce a la mitad en cada iteración, incluso para un array de 1,000,000 de elementos, solo tomará a lo sumo unas 20 operaciones encontrar el resultado.
* **Complejidad Espacial:** $O(1)$ — Solo requiere un par de variables para los punteros (si se implementa de forma iterativa).

---

## Requisito de orden para la búsqueda binaria en Python
Para que la búsqueda binaria funcione correctamente, **el arreglo de entrada DEBE estar ordenado**. Si no está ordenado, el resultado será incorrecto.

Las funciones del repositorio no verifican el orden: hacerlo costaría $O(N)$.
Para una entrada vacía o un objetivo ausente devuelven `-1`. Si hay duplicados
pueden devolver cualquiera de las posiciones coincidentes.

| Variante | Tiempo promedio | Peor caso | Espacio auxiliar |
|---|---:|---:|---:|
| Iterativa | O(log N) | O(log N) | O(1) |
| Recursiva | O(log N) | O(log N) | O(log N) por llamadas |

El mejor caso es $O(1)$ si el elemento central coincide. Los índices ocupan
espacio constante y la lista original no se copia.

## Cuándo usar o evitar la búsqueda binaria en Python

Es útil para múltiples búsquedas sobre una secuencia ordenada con acceso por
índice. Para una sola búsqueda en datos desordenados puede ser mejor un recorrido
lineal que ordenar primero; para una lista enlazada, acceder al centro no es
constante y se pierde la ventaja habitual.

## Representación visual de la búsqueda binaria en Python

Buscar es como abrir un diccionario por la mitad y descartar las páginas que
no pueden contener la palabra. Para buscar `7`:

```text
Índices:       0   1   2   3   4
Valores:      [1,  3,  5,  7,  9]
Intervalo:     ^       ^       ^
             izq     medio    der     5 < 7: descartar índices 0..2
Intervalo:                 ^   ^
                         izq   der
Medio:                   7             encontrado en índice 3
```

## Trampas y casos borde de la búsqueda binaria en Python

- **Buscar en datos desordenados:** ordenar o comprobar la precondición antes
  de buscar; ordenar modifica las posiciones si se hace sobre la misma lista.
- **Excluir el último candidato:** con extremos inclusivos usa
  `izquierda <= derecha` y prueba listas vacías y de un elemento.
- **No reducir el intervalo:** después de descartar el medio usa `medio + 1`
  o `medio - 1`, según el lado, para evitar ciclos infinitos.
- **Suponer que encuentra el primer duplicado:** la búsqueda general puede
  devolver cualquier coincidencia; usa una variante de límite inferior si
  necesitas la primera.

## Aplicaciones de la búsqueda binaria en Python y sistemas

- Buscar un identificador en una colección ordenada en memoria.
- Encontrar el punto de inserción de un evento en una lista por fecha.
- Consultar umbrales en tablas ordenadas, como rangos de precios o tarifas.

## Preguntas de entrevista sobre búsqueda binaria en Python

- **¿La entrada debe estar ordenada?** Sí; las implementaciones locales
  suponen orden ascendente y no lo comprueban.
- **¿Qué ocurre si hay duplicados?** Puede devolver cualquier índice
  coincidente; para el primero se necesita otra variante.
- **¿Qué devuelve si no encuentra el valor?** Las funciones locales devuelven
  `-1`, también para una lista vacía.
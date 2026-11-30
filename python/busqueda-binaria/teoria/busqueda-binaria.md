# Guía Definitiva de Búsqueda Binaria (Binary Search)

La **Búsqueda Binaria** es uno de los algoritmos más eficientes y elegantes en ciencias de la computación. Permite encontrar la posición de un valor objetivo dentro de un **arreglo previamente ordenado**.

---

## ¿Cómo funciona?

A diferencia de una búsqueda lineal (que revisa elemento por elemento en tiempo $O(N)$), la búsqueda binaria aplica el principio de **"Divide y Vencerás"**:
1. Se establecen dos punteros: `izquierda` (al principio del array) y `derecha` (al final).
2. Se calcula el elemento del **medio**: `medio = (izquierda + derecha) // 2`.
3. Se compara el valor del medio con el `objetivo`:
   * Si coinciden, ¡lo encontramos! Retornamos su índice.
   * Si el objetivo es **menor** que el elemento del medio, descartamos toda la mitad derecha moviendo `derecha = medio - 1`.
   * Si el objetivo es **mayor**, descartamos toda la mitad izquierda moviendo `izquierda = medio + 1`.
4. El proceso se repite dividiendo el espacio de búsqueda a la mitad en cada paso hasta encontrar el elemento o cruzar los punteros.

---

## Complejidad Temporal y Espacial

* **Complejidad Temporal:** $O(\log N)$ — Como el espacio de búsqueda se reduce a la mitad en cada iteración, incluso para un array de 1,000,000 de elementos, solo tomará a lo sumo unas 20 operaciones encontrar el resultado.
* **Complejidad Espacial:** $O(1)$ — Solo requiere un par de variables para los punteros (si se implementa de forma iterativa).

---

## Requisito Indispensable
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

## Cuándo usarla y cuándo evitarla

Es útil para múltiples búsquedas sobre una secuencia ordenada con acceso por
índice. Para una sola búsqueda en datos desordenados puede ser mejor un recorrido
lineal que ordenar primero; para una lista enlazada, acceder al centro no es
constante y se pierde la ventaja habitual.
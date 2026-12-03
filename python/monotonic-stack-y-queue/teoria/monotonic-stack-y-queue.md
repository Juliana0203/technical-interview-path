# Pila y cola monótonas en Python | Monotonic Stack and Queue

**Idea central:** Una pila o cola monótona mantiene candidatos ordenados para
encontrar vecinos mayores o menores, o extremos de una ventana. Cada elemento
entra y sale como máximo una vez: el recorrido completo cuesta O(n).

## Definición y funcionamiento interno

Imagina una fila de candidatos: cuando llega alguien mejor que los anteriores,
estos se descartan si ya no podrán ganar. Una **pila monótona** conserva valores
o índices en orden creciente o decreciente. Una **cola monótona** añade la
posibilidad de retirar candidatos antiguos por el frente, por lo que funciona
especialmente bien con ventanas deslizantes (*sliding windows*).

En Python, una `list` sirve como pila; `collections.deque` permite añadir y
retirar por ambos extremos. Ambas guardan referencias a objetos, no una copia de
la entrada. Usar índices permite distinguir duplicados, calcular distancias y
expulsar elementos que salen de la ventana.

## Complejidad de operaciones en Python

`n` es el tamaño de entrada, `k` el ancho de ventana y `m` el tamaño actual de
la estructura. La amortización reparte las eliminaciones entre todos los
elementos: no significa que cada llamada individual sea siempre constante.

| Operación | Descripción | Promedio amortizado | Peor caso individual | Espacio auxiliar |
|---|---|---:|---:|---:|
| Añadir a pila monótona | Descarta candidatos dominados y añade uno | O(1) | O(m) | O(m) |
| Añadir a deque monótona | Descarta dominados por detrás y añade | O(1) | O(m) | O(m) |
| Retirar vencidos del frente | Elimina índices fuera de la ventana | O(1) | O(m) | O(1) adicional |
| Siguiente mayor / temperaturas | Recorre los índices una vez | O(n) | O(n) total | O(n) |
| Máximos de ventana | Usa deque decreciente de índices | O(n) | O(n) total | O(k), sin contar salida |

Los límites amortizados suponen operaciones de extremos O(1) y se aplican
también en el peor caso del recorrido completo: cada índice se inserta una vez
y se elimina como máximo una vez.

## Operaciones paso a paso

### Siguiente mayor con pila decreciente

1. Recorre los valores de izquierda a derecha y guarda índices pendientes.
2. Mientras el valor actual sea **estrictamente mayor** que el del índice en
   la cima, retira ese índice y registra el valor actual como su respuesta.
3. Añade el índice actual. Los pendientes al final no tienen siguiente mayor.

En `next_greater_values`, `None` representa que no hay respuesta, incluso si
la entrada contiene valores negativos. Una lista vacía produce `[]`.

### Temperaturas diarias con pila

Se aplica el mismo procedimiento, pero se guarda `indice_actual - pendiente`.
Una temperatura igual no es más cálida; los índices sin respuesta reciben 0.

### Máximo de ventana con deque decreciente

1. Retira por el frente los índices anteriores al inicio de la ventana.
2. Retira por detrás los índices cuyos valores sean menores o iguales al nuevo.
3. Añade el nuevo índice. El frente es el índice del máximo.
4. Emite el máximo solo cuando hay `k` elementos. Se exige `1 <= k <= n`.

La comparación `<=` conserva el índice más reciente de valores iguales, que
vence después. También se puede conservar ambos con `<`, si se gestionan bien
los vencimientos.

## Representación visual

```text
Siguiente mayor: [2, 1, 3]
índice 0: pila [0]             pendiente: 2
índice 1: pila [0, 1]          pendientes: 2, 1
índice 2: 3 > 1 y 3 > 2        resolver ambos con 3
resultado: [3, 3, None]

Máximo de ventana k=3: [1, 3, 2, 4]
ventana [1, 3, 2] -> deque de índices [1, 2] -> 3
ventana [3, 2, 4] -> deque de índices [3]    -> 4
```

## Cuándo usar y cuándo evitar estas estructuras

Usa una pila para el siguiente elemento mayor/menor, o una deque para extremos
de ventanas con expiración ordenada. Una búsqueda directa puede ser más simple
para entradas diminutas; para consultas arbitrarias con modificaciones, una
estructura de rangos como un árbol de segmentos puede ser más adecuada. Una
pila monótona no responde consultas arbitrarias por sí sola.

## Trampas y casos borde

- **Iguales tratados como mayores:** decide si la condición es estricta y usa
  `<` o `<=` en consecuencia.
- **Guardar valores en lugar de índices:** guarda índices para distinguir
  duplicados y detectar expiraciones.
- **Ventana inválida:** valida explícitamente `k <= 0`, `k > n` y entrada vacía.
- **`pop(0)` en listas:** usa `deque.popleft()` para no desplazar toda la lista.
- **Confundir coste individual con amortizado:** un solo paso puede retirar
  muchos candidatos, pero cada candidato se retira como máximo una vez.

## Aplicaciones en sistemas

- Máximos móviles de métricas de latencia o consumo de recursos.
- Detección del siguiente precio superior en series temporales.
- Mantenimiento de límites de valores en una ventana de eventos.

## Preguntas de entrevista

- **¿Por qué no es O(n²) el `while` interno?** Cada índice se añade y retira
  como máximo una vez durante el recorrido.
- **¿Pila o deque?** Pila para candidatos pendientes; deque cuando también
  necesitas expulsar candidatos antiguos del frente.
- **¿Qué ocurre con duplicados?** Depende de si buscas un valor estrictamente
  mayor y de si conservas el índice más reciente en la deque.

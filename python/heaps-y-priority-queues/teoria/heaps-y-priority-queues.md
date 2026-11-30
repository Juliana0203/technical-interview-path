# Montículos y colas de prioridad (Heaps y Priority Queues) en Python

**Idea central:** Un heap mantiene una prioridad extrema en su raíz para
gestionar tareas o extraer mínimos. En Python, consultar la raíz cuesta O(1)
y añadir o extraer cuesta O(log n) amortizado en la implementación local.

## Definición y memoria de heaps en Python

Un min-heap es un árbol binario completo donde cada padre es menor o igual que
sus hijos. Es como una fila en la que siempre atiendes la menor prioridad antes
que el resto. La [implementación](../heaps-y-priority-queues.py) guarda el árbol
en una lista de referencias: para el índice `i`, sus hijos están en `2*i+1` y
`2*i+2`; su padre en `(i-1)//2`. Solo la raíz está garantizada como mínimo:
el resto de la lista no está completamente ordenado.

## Operaciones y complejidad de heaps en Python

Con `n` elementos:

| Operación | Descripción | Promedio | Peor caso | Espacio auxiliar |
|---|---|---:|---:|---:|
| Construcción | Copia y reordena de abajo arriba | O(n) | O(n) | O(n) por copia |
| `peek` | Consulta la raíz | O(1) | O(1) | O(1) |
| `push` | Agrega y asciende | O(log n) amortizado | O(n) con redimensionamiento de lista | O(1), salvo redimensionamiento |
| `pop` | Extrae la raíz y desciende | O(log n) amortizado | O(n) si la lista reduce capacidad | O(1), salvo redimensionamiento |

La operación de construir un heap completo no cuesta `O(n log n)`: la mayoría
de los nodos están cerca de las hojas y recorren pocos niveles.

## Operaciones y casos borde de heaps en Python

1. **Construir:** copia los elementos y, de derecha a izquierda, baja cada nodo
   interno hasta cumplir la propiedad de heap.
2. **Insertar:** agrega al final e intercambia con el padre mientras sea menor.
3. **Consultar:** devuelve la raíz sin cambiar la estructura.
4. **Extraer:** guarda la raíz, mueve el último elemento a la raíz y lo
   intercambia con el menor hijo hasta restaurar el orden. Duplicados y
   negativos son válidos; `peek` y `pop` en un heap vacío lanzan `IndexError`.

```python
import heapq
valores = [5, 1, 3]
heapq.heapify(valores)
assert heapq.heappop(valores) == 1
```

## Cuándo usar o evitar heaps en Python

Usa un heap para extraer repetidamente el menor elemento o gestionar prioridades.
Para buscar cualquier elemento, el heap no garantiza búsqueda rápida; un
diccionario puede ser mejor. Para recorrer todo en orden, ordenar una lista
puede ser más sencillo.

## Representación visual de un min-heap en Python

Una cola de prioridad se parece a una sala de urgencias: sale primero quien
tiene la prioridad más urgente, no necesariamente quien llegó primero.

```text
Min-heap:              1             Lista: [1, 3, 5, 7, 9]
                      / \
                     3   5
                    / \
                   7   9

insertar 2 -> [1, 3, 2, 7, 9, 5]
                     2 asciende al intercambiarse con 5
```

Cada padre es menor o igual que sus hijos; las posiciones entre ramas no
necesitan estar ordenadas.

## Trampas y casos borde de heaps en Python

- **Tratar el heap como una lista ordenada:** solo la raíz es el mínimo;
  extrae sucesivamente o usa `sorted` si necesitas todo en orden.
- **Confundir min-heap con max-heap:** `heapq` usa el mínimo por defecto;
  adapta las prioridades si necesitas extraer el máximo.
- **Consultar o extraer del vacío:** comprueba que haya elementos o maneja
  `IndexError`; prueba también un único elemento.
- **Comparar objetos no comparables con igual prioridad:** usa una tupla
  `(prioridad, contador, objeto)` con contador único para desempatar.

## Aplicaciones de heaps en Python y sistemas

- Planificar tareas según prioridad o fecha límite.
- Seleccionar el siguiente nodo en algoritmos como Dijkstra.
- Obtener los elementos más relevantes de un flujo de datos.

## Preguntas de entrevista sobre heaps en Python

- **¿Un min-heap está completamente ordenado?** No; cada padre es menor o
  igual que sus hijos, pero solo la raíz garantiza el mínimo.
- **¿Cuál es la diferencia entre `heapify` y ordenar?** `heapify` organiza
  la lista como heap en O(n); no produce una lista totalmente ordenada.
- **¿Qué ocurre al extraer de un heap vacío?** `heapq.heappop` y la
  implementación local lanzan `IndexError`.

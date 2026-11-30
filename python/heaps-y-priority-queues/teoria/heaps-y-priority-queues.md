# Heaps y colas de prioridad

## Definición y memoria

Un min-heap es un árbol binario completo donde cada padre es menor o igual que
sus hijos. Es como una fila en la que siempre atiendes la menor prioridad antes
que el resto. La [implementación](../heaps-y-priority-queues.py) guarda el árbol
en una lista de referencias: para el índice `i`, sus hijos están en `2*i+1` y
`2*i+2`; su padre en `(i-1)//2`. Solo la raíz está garantizada como mínimo:
el resto de la lista no está completamente ordenado.

## Operaciones y complejidad

Con `n` elementos:

| Operación | Descripción | Promedio | Peor caso | Espacio auxiliar |
|---|---|---:|---:|---:|
| Construcción | Copia y reordena de abajo arriba | O(n) | O(n) | O(n) por copia |
| `peek` | Consulta la raíz | O(1) | O(1) | O(1) |
| `push` | Agrega y asciende | O(log n) amortizado | O(n) con redimensionamiento de lista | O(1), salvo redimensionamiento |
| `pop` | Extrae la raíz y desciende | O(log n) amortizado | O(n) si la lista reduce capacidad | O(1), salvo redimensionamiento |

La operación de construir un heap completo no cuesta `O(n log n)`: la mayoría
de los nodos están cerca de las hojas y recorren pocos niveles.

## Paso a paso y casos borde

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

## Cuándo usar y cuándo evitar

Usa un heap para extraer repetidamente el menor elemento o gestionar prioridades.
Para buscar cualquier elemento, el heap no garantiza búsqueda rápida; un
diccionario puede ser mejor. Para recorrer todo en orden, ordenar una lista
puede ser más sencillo.

# Árboles binarios y árboles binarios de búsqueda

## Definición y memoria

Un árbol binario es una jerarquía de nodos con hasta dos hijos, como un árbol
genealógico en el que cada persona tiene hasta dos descendientes. En Python cada
nodo es un objeto con referencias a sus hijos; los nodos no necesitan estar
contiguos. En un BST, todos los valores del subárbol izquierdo son menores que
el nodo y los del derecho mayores. La [implementación](../arboles-binarios-y-bst.py)
no admite duplicados ni se balancea automáticamente.

## Operaciones y complejidad

Con `n` nodos y altura `h`, `h = O(log n)` si el árbol está balanceado y
`h = O(n)` si se degenera. El promedio indicado supone un árbol de altura
logarítmica; no está garantizado para cualquier orden de inserción.

| Operación | Descripción | Promedio balanceado | Peor caso | Espacio auxiliar |
|---|---|---:|---:|---:|
| `insert` | Inserta una hoja, ignora duplicados | O(log n) | O(n) | O(1) |
| `contains` | Compara y desciende | O(log n) | O(n) | O(1) |
| `remove` | Elimina y reconecta | O(log n) | O(n) | O(1) |
| `inorder` | Recorre izquierda, raíz, derecha | O(n) | O(n) | O(n), incluida salida |

## Funcionamiento y casos borde

1. **Insertar y buscar:** compara con la raíz y elige izquierda o derecha hasta
   encontrar el valor o una referencia vacía. En un árbol vacío, la inserción
   crea la raíz. Insertar un duplicado devuelve `False`.
2. **Eliminar:** si no existe devuelve `False`. Para una hoja, retira el enlace;
   con un hijo, conecta el padre con ese hijo; con dos hijos, copia el mínimo del
   subárbol derecho y elimina ese sucesor, que tiene como máximo un hijo.
3. **Inorder:** usa una pila para descender a la izquierda; luego visita el nodo
   y continúa por la derecha. Un BST válido produce valores ordenados.

```python
# Insertar 5, 3, 7: el recorrido inorder es [3, 5, 7].
```

## Cuándo usar y cuándo evitar

Un BST permite buscar, insertar y recorrer ordenadamente. Si se garantiza
balance, sirve para consultas de rango. Evita asumir `O(log n)` en el árbol
simple: insertar valores ordenados puede producir una cadena. Para búsqueda por
clave sin orden, un diccionario suele ser más simple; para un mínimo frecuente,
un heap puede ser más apropiado.

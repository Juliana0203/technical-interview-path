# Recorridos de árboles binarios en Python | DFS y BFS

**Idea central:** DFS explora una rama antes de retroceder; BFS visita el árbol
por niveles. Ambos visitan n nodos en O(n); usan espacio auxiliar proporcional
a la altura o al ancho, respectivamente.

## Definición y funcionamiento interno

Imagina recorrer un edificio: DFS visita una habitación y sus pasillos antes
de volver; BFS revisa todas las habitaciones de una planta antes de subir. Un
árbol binario tiene una raíz y cada nodo puede referenciar un hijo izquierdo y
uno derecho. En memoria los nodos son objetos enlazados por referencias: no
tienen que estar contiguos.

En **depth-first search (DFS)** el orden indica cuándo se visita la raíz:
preorder antes de los hijos, inorder entre ellos y postorder después. En
**breadth-first search (BFS)** una cola visita de izquierda a derecha por
niveles. El ejemplo supone un árbol finito sin ciclos ni nodos compartidos.

## Operaciones y complejidad en Python

`n` es el número de nodos, `h` la altura y `w` el ancho máximo de un nivel.
Los tiempos promedio y peor caso son iguales: se visita cada nodo. Las salidas
almacenan O(n) valores además del espacio auxiliar indicado.

| Operación | Orden | Tiempo promedio | Peor tiempo | Espacio auxiliar |
|---|---|---:|---:|---:|
| Preorder iterativo | raíz, izquierda, derecha | O(n) | O(n) | O(h) |
| Inorder iterativo | izquierda, raíz, derecha | O(n) | O(n) | O(h) |
| Postorder iterativo | izquierda, derecha, raíz | O(n) | O(n) | O(h) |
| BFS por niveles | nivel por nivel | O(n) | O(n) | O(w) |

En un árbol degenerado `h` puede ser n; en uno balanceado es O(log n).
El ancho `w` puede ser O(n). Las listas de resultados consumen O(n) extra.
La pila iterativa evita el límite de recursión de Python.

## Detalle de recorridos DFS y BFS

### Preorder: raíz, izquierda, derecha

1. Apila la raíz si existe.
2. Desapila y visita el nodo.
3. Apila primero el hijo derecho y después el izquierdo: la pila LIFO procesa
   el izquierdo primero. Repite hasta vaciarla.

### Inorder: izquierda, raíz, derecha

1. Apila la cadena de hijos izquierdos.
2. Desapila y visita el nodo superior.
3. Continúa por su hijo derecho; repite hasta terminar.

En un BST válido, inorder produce valores ordenados; en un árbol binario
arbitrario no necesariamente. Una raíz vacía devuelve `[]`.

### Postorder: izquierda, derecha, raíz

La pila guarda pares `(nodo, visitado)`. Al encontrar un nodo por primera vez,
apila el mismo nodo marcado, luego el derecho y luego el izquierdo. Cuando
extrae el nodo marcado, ambos subárboles ya fueron procesados y se visita.
El árbol vacío produce `[]`.

### BFS: recorrido por niveles

Una `deque` comienza con la raíz. En cada iteración se captura el tamaño actual
de la cola: ese número corresponde al nivel presente. Se extraen exactamente
esos nodos, se agregan sus hijos y se guarda una lista por nivel. La raíz vacía
produce `[]`.

## Representación visual

```text
        1             preorder:  1, 2, 4, 3
       / \            inorder:   4, 2, 1, 3
      2   3           postorder: 4, 2, 3, 1
     /                BFS:       [1], [2, 3], [4]
    4
```

## Cuándo usar y cuándo evitar DFS/BFS

Usa preorder para serializar o copiar una estructura; inorder para leer un BST
en orden; postorder para procesar hijos antes del padre; BFS para distancias
por niveles o vistas laterales. BFS puede consumir mucha memoria en árboles
anchos; DFS recursivo puede superar el límite de recursión en árboles profundos.
Si el objeto es realmente un grafo con ciclos, agrega un conjunto de visitados.

## Trampas y casos borde

- **Orden de hijos en la pila:** inserta primero el derecho para procesar el
  izquierdo primero.
- **Raíz vacía:** comprueba `None` antes de acceder al nodo.
- **Profundidad extrema:** usa un recorrido iterativo para evitar
  `RecursionError`.
- **Mezclar niveles BFS:** captura `len(queue)` antes de procesar el nivel.
- **Suponer que inorder siempre ordena:** solo garantiza orden en un BST válido.

## Aplicaciones en ingeniería de software

- Recorrer y transformar árboles de sintaxis en compiladores.
- Explorar sistemas de archivos y jerarquías de componentes.
- Serializar estructuras jerárquicas o calcular vistas por nivel.

## Preguntas de entrevista

- **¿En qué orden visita preorder?** Raíz, subárbol izquierdo, subárbol derecho.
- **¿Por qué usar una cola en BFS?** Su orden FIFO procesa primero los nodos
  descubiertos antes, manteniendo los niveles.
- **¿DFS siempre usa O(log n)?** No; en un árbol degenerado su altura puede ser n.

# 🐍 Estructuras de Datos y Algoritmos en Python | Data Structures and Algorithms

Repositorio de estudio estructurado, modular y práctico sobre **estructuras de datos (data structures), algoritmos (algorithms) y patrones de resolución de problemas (problem-solving patterns)** en **Python**.

Está pensado como una guía de referencia para **estudiantes universitarios** que estén cursando materias de algoritmos y estructuras de datos o preparándose para **entrevistas técnicas (technical interviews)** de ingeniería de software.

La ruta está basada en [coding-interview-university](https://github.com/jwasham/coding-interview-university) y se complementa con la práctica de [practice-python](https://github.com/jwasham/practice-python).

---

## 🎯 ¿Qué encontrarás en cada tema?

Los materiales se organizan por tema dentro de `python/`. La estructura habitual facilita encontrar la teoría, el código y los ejercicios:

```text
python/
└── <tema>/
    ├── teoria/<tema>.md          # Explicación, complejidad y casos importantes
    ├── <tema>.py                 # Implementación en Python
    ├── ejercicios/               # Problemas de práctica *_leetcode.py
    ├── ejemplos/                 # Fragmentos demostrativos adicionales
    └── recursos/                 # Material complementario
```

Las carpetas `ejemplos/` y `recursos/` aparecen solo cuando hay material de ese tipo. No todos los temas tienen todavía una guía completa, implementación o ejercicios; los fragmentos de ejemplo no sustituyen una implementación desde cero.
Los materiales anteriores se han conservado: su contenido, formato y soluciones aún pueden requerir revisión para cumplir todos los estándares del repositorio.

## 🧭 Cómo usar este repositorio

- **Para estudiar:** empieza por la guía de teoría y revisa sus ejemplos, complejidades y casos borde; después consulta la implementación.
- **Para entrevistas:** intenta resolver los ejercicios de `ejercicios/` por tu cuenta y compara tu solución con las implementaciones disponibles.
- **Para buscar ejercicios:** consulta el [índice de LeetCode en Python](LEETCODE_INDEX.md) por número, nombre, tema o patrón.
- **Para practicar localmente en Windows:**

  ```powershell
  git clone https://github.com/Juliana0203/technical-interview-path.git
  cd technical-interview-path
  python python\manipulacion-de-bits\manipulacion-de-bits.py
  ```

  En macOS o Linux, reemplaza las barras invertidas de la ruta por `/`.

### Pruebas automáticas

Con Python 3.12 o posterior, crea y activa un entorno virtual, instala las
dependencias y ejecuta las comprobaciones. En Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
ruff check .
pytest -v
```

En macOS o Linux, activa el entorno con `source .venv/bin/activate`.
La suite también ejecuta las pruebas `unittest` existentes mediante pytest.

## 🔎 Búsqueda rápida por tema y patrón | Quick Search

Busca con `Ctrl+F` por cualquiera de estas palabras clave y abre la carpeta del tema:

| Tema y palabras clave | Carpeta |
|---|---|
| Complejidad algorítmica, Big O, time and space complexity | [Complejidad](python/complejidad-algoritmica/) |
| Estructuras de datos, data structures | [Guía general](python/estructuras-de-datos/) |
| Arreglos, vectores dinámicos, arrays, dynamic arrays | [Arrays](python/arrays/) |
| Sumas prefijas, prefix sum, difference array, sumas de rangos | [Prefix Sum y diferencias](python/prefix-sum-y-diferencias/) |
| Búsqueda binaria de respuestas, binary search on answer, bisect, límites de inserción | [Búsqueda binaria en respuestas y bisect](python/busqueda-binaria-espacio-respuestas/) |
| Listas enlazadas, linked lists | [Listas enlazadas](python/listas-enlazadas/) |
| Pilas y colas, stacks, queues, LIFO, FIFO | [Pilas y colas](python/pilas-y-colas/) |
| Pila monótona, monotonic stack, cola monótona, monotonic queue | [Pila y cola monótonas](python/monotonic-stack-y-queue/) |
| Tablas hash, hash maps, hash tables, dictionaries | [Tablas hash](python/tablas-hash/) |
| Conjuntos, sets, deduplicación | [Conjuntos](python/conjuntos/) |
| Búsqueda binaria, binary search | [Búsqueda binaria](python/busqueda-binaria/) |
| Manipulación de bits, bit manipulation, bitwise, bitmask | [Bits](python/manipulacion-de-bits/) |
| Dos punteros, two pointers, ventana deslizante, sliding window | [Two Pointers y Sliding Window](python/two-pointers-y-sliding-window/) |
| Árboles binarios, binary trees, binary search tree, BST | [Árboles y BST](python/arboles-binarios-y-bst/) |
| Árboles balanceados, AVL, balanced trees, validación de BST | [Árboles AVL y validación](python/arboles-balanceados-avl-bst/) |
| Recorridos de árboles, tree traversals, preorder, inorder, postorder, DFS, BFS | [Recorridos de árboles](python/recorridos-arboles-dfs-bfs/) |
| Montículos, heaps, colas de prioridad, priority queues | [Heaps](python/heaps-y-priority-queues/) |
| Ordenamiento, sorting, merge sort, quick sort, counting sort | [Ordenamiento clásico](python/algoritmos-ordenamiento-clasicos/) |
| Selección, quickselect, top-k, k-ésimo mayor, kth largest, heap | [Quickselect y Top-K](python/ordenamiento-y-busqueda-top-k/) |
| Intervalos, intervals, sweep line, merge intervals, solapamientos | [Intervalos y Sweep Line](python/intervalos-y-sweep-line/) |
| Grafos, graphs, búsqueda en profundidad y anchura, DFS, BFS | [Grafos](python/grafos-representacion-dfs-bfs/) |

La **programación dinámica (dynamic programming)** y otros patrones figuran
como pendientes en el mapa de estudio; todavía no tienen carpeta propia.

## 🏷️ Topics y descripción sugeridos para GitHub

Estos valores son sugerencias para copiar en la configuración del repositorio;
no se aplican automáticamente.

**Topics** (uno por etiqueta):

```text
python
data-structures
algorithms
coding-interviews
technical-interview
interview-preparation
leetcode
computer-science
big-o
binary-search
dynamic-programming
graph-algorithms
study-guide
```

`dynamic-programming` describe un tema planificado de la ruta, no material ya
disponible.

**Descripción corta:**

```text
Guía de estructuras de datos, algoritmos y entrevistas técnicas en Python | Python data structures, algorithms and coding interview study guide.
```

## 🗺️ Mapa de estudio

**Disponible** indica que ya hay material de estudio; no implica que todos sus archivos cumplan todavía el formato completo. **Completado** identifica los temas desarrollados; **pendiente** indica que aún falta abordarlos como tema de la ruta. El detalle y los enlaces a archivos están en el [índice de estudio](#índice-de-estudio-de-python).

### Fase 1: Fundamentos y estructuras lineales | Foundations and Linear Data Structures

| # | Tema | Estado |
|---:|---|---|
| 01 | [Notación Big O y complejidad (Big O and Complexity)](python/complejidad-algoritmica/) | Disponible |
| 02 | [Arreglos y vectores dinámicos (Arrays and Dynamic Arrays)](python/arrays/) | Disponible |
| 03 | [Listas enlazadas (Linked Lists)](python/listas-enlazadas/) | Disponible |
| 04 | [Pilas y colas (Stacks and Queues)](python/pilas-y-colas/) | Disponible |
| 05 | [Tablas hash (Hash Maps)](python/tablas-hash/) y [conjuntos (Sets)](python/conjuntos/) | Disponible |
| 06 | [Búsqueda binaria (Binary Search)](python/busqueda-binaria/) | Disponible |

### Fase 2: Bits y patrones sobre arreglos | Bits and Array Patterns

| # | Tema | Estado |
|---:|---|---|
| 07 | [Manipulación de bits (Bit Manipulation)](python/manipulacion-de-bits/) | Completado |
| 08 | [Dos punteros y ventana deslizante (Two Pointers and Sliding Window)](python/two-pointers-y-sliding-window/) | Completado |
| 09 | [Sumas prefijas y arreglos de diferencia (Prefix Sum and Difference Arrays)](python/prefix-sum-y-diferencias/) | Completado |
| 10 | [Búsqueda binaria en el espacio de respuestas y `bisect` (Binary Search on Answer)](python/busqueda-binaria-espacio-respuestas/) | Completado |
| 11 | [Pila y cola monótonas (Monotonic Stack and Monotonic Queue)](python/monotonic-stack-y-queue/) | Completado |

### Fase 3: Árboles, heaps y ordenamiento | Trees, Heaps and Sorting

| # | Tema | Estado |
|---:|---|---|
| 12 | [Árboles binarios y de búsqueda (Binary Trees and BST)](python/arboles-binarios-y-bst/) | Completado |
| 13 | [Recorridos en árboles (Tree Traversals): DFS y BFS](python/recorridos-arboles-dfs-bfs/) | Completado |
| 14 | [Árboles balanceados y validación (Balanced Trees and Validation)](python/arboles-balanceados-avl-bst/) | Completado |
| 15 | [Montículos y colas de prioridad (Heaps and Priority Queues)](python/heaps-y-priority-queues/) | Completado |
| 16 | [Algoritmos de ordenamiento clásicos (Sorting Algorithms)](python/algoritmos-ordenamiento-clasicos/) | Completado |
| 17 | [Quickselect y problemas Top-K](python/ordenamiento-y-busqueda-top-k/) | Completado |
| 18 | [Intervalos y barrido de línea (Intervals and Sweep Line)](python/intervalos-y-sweep-line/) | Completado |

### Fase 4: Grafos, tries y recursividad | Graphs, Tries and Recursion

| # | Tema | Estado |
|---:|---|---|
| 19 | [Grafos (Graphs): representación, BFS y DFS](python/grafos-representacion-dfs-bfs/) | Completado |
| 20 | Detección de ciclos y grafos bipartitos (Cycle Detection and Bipartite Graphs) | Pendiente |
| 21 | Orden topológico (Topological Sort) | Pendiente |
| 22 | Conjuntos disjuntos (Union-Find) | Pendiente |
| 23 | Caminos más cortos (Shortest Paths) | Pendiente |
| 24 | Árbol de expansión mínima (Minimum Spanning Tree) | Pendiente |
| 25 | Árboles de prefijos (Tries) | Pendiente |
| 26 | Cadenas y hashing (Strings and Hashing) | Pendiente |
| 27 | Recursividad y memoización (Recursion and Memoization) | Pendiente |
| 28 | Vuelta atrás y combinatoria (Backtracking and Combinatorics) | Pendiente |

### Fase 5: Programación dinámica y estructuras avanzadas | Dynamic Programming and Advanced Structures

| # | Tema | Estado |
|---:|---|---|
| 29 | Programación dinámica 1D (1D Dynamic Programming) | Pendiente |
| 30 | Programación dinámica: problema de la mochila (Knapsack) | Pendiente |
| 31 | Programación dinámica 2D: cuadrículas y cadenas (Grids and Strings) | Pendiente |
| 32 | Programación dinámica sobre árboles (Dynamic Programming on Trees) | Pendiente |
| 33 | Algoritmos voraces (Greedy Algorithms) | Pendiente |
| 34 | Matemática y teoría de números (Math and Number Theory) | Pendiente |
| 35 | Árbol de Fenwick (Fenwick Tree) | Pendiente |
| 36 | Árbol de segmentos (Segment Tree) | Pendiente |

## Índice de estudio de Python

### Sumas prefijas y arreglos de diferencia (Prefix Sum) — completado
- [Teoría](python/prefix-sum-y-diferencias/teoria/prefix-sum-y-diferencias.md) e [implementación](python/prefix-sum-y-diferencias/prefix_sum_y_diferencias.py).
- Ejercicios: [303 — Range Sum Query - Immutable](python/prefix-sum-y-diferencias/ejercicios/range_sum_query_immutable_leetcode.py), [560 — Subarray Sum Equals K](python/prefix-sum-y-diferencias/ejercicios/subarray_sum_equals_k_leetcode.py), [304 — Range Sum Query 2D - Immutable](python/prefix-sum-y-diferencias/ejercicios/range_sum_query_2d_immutable_leetcode.py), [1109 — Corporate Flight Bookings](python/prefix-sum-y-diferencias/ejercicios/corporate_flight_bookings_leetcode.py).

### Búsqueda binaria en el espacio de respuestas y `bisect` — completado
- [Teoría](python/busqueda-binaria-espacio-respuestas/teoria/busqueda-binaria-espacio-respuestas.md) e [implementación](python/busqueda-binaria-espacio-respuestas/busqueda_binaria_espacio_respuestas.py).
- Ejercicios: [69 — Sqrt(x)](python/busqueda-binaria-espacio-respuestas/ejercicios/sqrt_x_leetcode.py), [875 — Koko Eating Bananas](python/busqueda-binaria-espacio-respuestas/ejercicios/koko_eating_bananas_leetcode.py), [1011 — Capacity To Ship Packages Within D Days](python/busqueda-binaria-espacio-respuestas/ejercicios/capacity_to_ship_packages_within_d_days_leetcode.py), [1482 — Minimum Number of Days to Make m Bouquets](python/busqueda-binaria-espacio-respuestas/ejercicios/minimum_number_of_days_to_make_m_bouquets_leetcode.py).

### Pila y cola monótonas (Monotonic Stack and Queue) — completado
- [Teoría](python/monotonic-stack-y-queue/teoria/monotonic-stack-y-queue.md) e [implementación](python/monotonic-stack-y-queue/monotonic_stack_y_queue.py).
- Ejercicios: [496 — Next Greater Element I](python/monotonic-stack-y-queue/ejercicios/next_greater_element_i_leetcode.py), [739 — Daily Temperatures](python/monotonic-stack-y-queue/ejercicios/daily_temperatures_leetcode.py), [402 — Remove K Digits](python/monotonic-stack-y-queue/ejercicios/remove_k_digits_leetcode.py), [1438 — Longest Continuous Subarray](python/monotonic-stack-y-queue/ejercicios/longest_continuous_subarray_with_absolute_diff_less_than_or_equal_to_limit_leetcode.py).

### Recorridos de árboles: preorder, inorder, postorder y BFS — completado
- [Teoría](python/recorridos-arboles-dfs-bfs/teoria/recorridos-arboles-dfs-bfs.md) e [implementación](python/recorridos-arboles-dfs-bfs/recorridos_arboles_dfs_bfs.py).
- Ejercicios: [144 — Binary Tree Preorder Traversal](python/recorridos-arboles-dfs-bfs/ejercicios/binary_tree_preorder_traversal_leetcode.py), [145 — Binary Tree Postorder Traversal](python/recorridos-arboles-dfs-bfs/ejercicios/binary_tree_postorder_traversal_leetcode.py), [102 — Binary Tree Level Order Traversal](python/recorridos-arboles-dfs-bfs/ejercicios/binary_tree_level_order_traversal_leetcode.py), [199 — Binary Tree Right Side View](python/recorridos-arboles-dfs-bfs/ejercicios/binary_tree_right_side_view_leetcode.py).

### Árboles balanceados AVL y validación de BST — completado
- [Teoría](python/arboles-balanceados-avl-bst/teoria/arboles-balanceados-avl-bst.md) e [implementación](python/arboles-balanceados-avl-bst/arboles_balanceados_avl_bst.py).
- Ejercicios: [110 — Balanced Binary Tree](python/arboles-balanceados-avl-bst/ejercicios/balanced_binary_tree_leetcode.py), [98 — Validate Binary Search Tree](python/arboles-balanceados-avl-bst/ejercicios/validate_binary_search_tree_leetcode.py), [108 — Convert Sorted Array to Binary Search Tree](python/arboles-balanceados-avl-bst/ejercicios/convert_sorted_array_to_binary_search_tree_leetcode.py), [230 — Kth Smallest Element in a BST](python/arboles-balanceados-avl-bst/ejercicios/kth_smallest_element_in_a_bst_leetcode.py).

### Ordenamiento clásico: Merge Sort, Quick Sort y Counting Sort — completado
- [Teoría](python/algoritmos-ordenamiento-clasicos/teoria/algoritmos-ordenamiento-clasicos.md) e [implementación](python/algoritmos-ordenamiento-clasicos/algoritmos_ordenamiento_clasicos.py).
- Ejercicios: [912 — Sort an Array](python/algoritmos-ordenamiento-clasicos/ejercicios/sort_an_array_leetcode.py), [75 — Sort Colors](python/algoritmos-ordenamiento-clasicos/ejercicios/sort_colors_leetcode.py), [88 — Merge Sorted Array](python/algoritmos-ordenamiento-clasicos/ejercicios/merge_sorted_array_leetcode.py), [1122 — Relative Sort Array](python/algoritmos-ordenamiento-clasicos/ejercicios/relative_sort_array_leetcode.py).

### Quickselect y problemas Top-K — completado
- [Teoría](python/ordenamiento-y-busqueda-top-k/teoria/ordenamiento-y-busqueda-top-k.md) e [implementación](python/ordenamiento-y-busqueda-top-k/ordenamiento_y_busqueda_top_k.py).
- Ejercicios: [215 — Kth Largest Element in an Array](python/ordenamiento-y-busqueda-top-k/ejercicios/kth_largest_element_in_an_array_leetcode.py), [347 — Top K Frequent Elements](python/ordenamiento-y-busqueda-top-k/ejercicios/top_k_frequent_elements_leetcode.py), [703 — Kth Largest Element in a Stream](python/ordenamiento-y-busqueda-top-k/ejercicios/kth_largest_element_in_a_stream_leetcode.py), [973 — K Closest Points to Origin](python/ordenamiento-y-busqueda-top-k/ejercicios/k_closest_points_to_origin_leetcode.py).

### Intervalos y barrido de línea (Intervals and Sweep Line) — completado
- [Teoría](python/intervalos-y-sweep-line/teoria/intervalos-y-sweep-line.md) e [implementación](python/intervalos-y-sweep-line/intervalos_y_sweep_line.py).
- Ejercicios: [56 — Merge Intervals](python/intervalos-y-sweep-line/ejercicios/merge_intervals_leetcode.py), [57 — Insert Interval](python/intervalos-y-sweep-line/ejercicios/insert_interval_leetcode.py), [435 — Non-overlapping Intervals](python/intervalos-y-sweep-line/ejercicios/non_overlapping_intervals_leetcode.py), [986 — Interval List Intersections](python/intervalos-y-sweep-line/ejercicios/interval_list_intersections_leetcode.py).

### Complejidad algorítmica y Big O — material existente
- [Teoría](python/complejidad-algoritmica/teoria/complejidad-algoritmica.md) y [referencia gráfica](python/complejidad-algoritmica/recursos/big-o-cheatsheet.pdf)
- Ejercicios: [Contains Duplicate](python/complejidad-algoritmica/ejercicios/contains-duplicate_leetcode.py), [Two Sum](python/complejidad-algoritmica/ejercicios/two-sum_leetcode.py), [Valid Anagram](python/complejidad-algoritmica/ejercicios/valid-anagram_leetcode.py), [Valid Palindrome](python/complejidad-algoritmica/ejercicios/valid-palindrome_leetcode.py).

### Estructuras de datos (Data Structures) — guía general
- [Introducción a estructuras de datos](python/estructuras-de-datos/teoria/estructuras-de-datos.md). Los temas específicos se encuentran a continuación.

### Arreglos y vectores dinámicos (Arrays) — material existente
- [Teoría](python/arrays/teoria/arrays.md), [array dinámico](python/arrays/arrays.py) y [ejemplo con listas](python/arrays/ejemplos/listas.py).
- Ejercicios: [27](python/arrays/ejercicios/remove-element_leetcode.py), [26](python/arrays/ejercicios/remove-duplicates-from-sorted-array_leetcode.py), [238](python/arrays/ejercicios/product-of-array-except-self_leetcode.py).

### Tablas hash (Hash Maps) — material existente
- [Teoría](python/tablas-hash/teoria/tablas-hash.md) e [implementación existente](python/tablas-hash/tablas-hash.py).
- Ejercicios: [383](python/tablas-hash/ejercicios/ransom-note_leetcode.py), [205](python/tablas-hash/ejercicios/isomorphic-strings_leetcode.py), [49](python/tablas-hash/ejercicios/group-anagrams_leetcode.py).

### Pilas y colas (Stacks and Queues) — material existente
- [Teoría](python/pilas-y-colas/teoria/pilas-y-colas.md) e [implementación](python/pilas-y-colas/pilas-y-colas.py).
- Ejercicios: [20](python/pilas-y-colas/ejercicios/valid-parentheses_leetcode.py), [155](python/pilas-y-colas/ejercicios/min-stack_leetcode.py), [150](python/pilas-y-colas/ejercicios/evaluate-reverse-polish-notation_leetcode.py).

### Conjuntos (Sets) — completado
- [Teoría](python/conjuntos/teoria/conjuntos.md), [implementación](python/conjuntos/conjuntos.py) y [ejemplo](python/conjuntos/ejemplos/conjuntos.py).
- Ejercicios: [349](python/conjuntos/ejercicios/intersection-of-two-arrays_leetcode.py), [202](python/conjuntos/ejercicios/happy-number_leetcode.py), [128](python/conjuntos/ejercicios/longest-consecutive-sequence_leetcode.py).

### Búsqueda binaria (Binary Search) — material existente
- [Teoría](python/busqueda-binaria/teoria/busqueda-binaria.md) e [implementaciones iterativa y recursiva](python/busqueda-binaria/busqueda-binaria.py).
- Ejercicios: [704](python/busqueda-binaria/ejercicios/binary-search_leetcode.py), [35](python/busqueda-binaria/ejercicios/search-insert-position_leetcode.py), [33](python/busqueda-binaria/ejercicios/search-in-rotated-sorted-array_leetcode.py).

### Listas enlazadas (Linked Lists) — material existente
- [Teoría](python/listas-enlazadas/teoria/listas-enlazadas.md), [implementación](python/listas-enlazadas/listas-enlazadas.py) y [ejemplo](python/listas-enlazadas/ejemplos/listas-enlazadas.py).
- Ejercicios: [Linked List Cycle](python/listas-enlazadas/ejercicios/linked-list-cycle_leetcode.py), [Merge Two Sorted Lists](python/listas-enlazadas/ejercicios/merge-two-sorted-lists_leetcode.py), [Remove Nth Node From End of List](python/listas-enlazadas/ejercicios/remove-nth-node-from-end-of-list_leetcode.py), [Reverse Linked List](python/listas-enlazadas/ejercicios/reverse-linked-list_leetcode.py).

### Árboles binarios y BST (Binary Trees) — completado
- [Teoría](python/arboles-binarios-y-bst/teoria/arboles-binarios-y-bst.md), [implementación](python/arboles-binarios-y-bst/arboles-binarios-y-bst.py) y [ejemplo](python/arboles-binarios-y-bst/ejemplos/arboles-binarios.py).
- Ejercicios: [104](python/arboles-binarios-y-bst/ejercicios/maximum-depth-of-binary-tree_leetcode.py), [700](python/arboles-binarios-y-bst/ejercicios/search-in-a-binary-search-tree_leetcode.py), [98](python/arboles-binarios-y-bst/ejercicios/validate-binary-search-tree_leetcode.py).

### Montículos y colas de prioridad (Heaps and Priority Queues) — completado
- [Teoría](python/heaps-y-priority-queues/teoria/heaps-y-priority-queues.md), [implementación](python/heaps-y-priority-queues/heaps-y-priority-queues.py) y [ejemplo](python/heaps-y-priority-queues/ejemplos/heaps.py).
- Ejercicios: [1046](python/heaps-y-priority-queues/ejercicios/last-stone-weight_leetcode.py), [215](python/heaps-y-priority-queues/ejercicios/kth-largest-element-in-an-array_leetcode.py), [703](python/heaps-y-priority-queues/ejercicios/kth-largest-element-in-a-stream_leetcode.py).

### Grafos (Graphs) — completado
- [Teoría](python/grafos-representacion-dfs-bfs/teoria/grafos-representacion-dfs-bfs.md), [implementación](python/grafos-representacion-dfs-bfs/grafos-representacion-dfs-bfs.py) y [ejemplo](python/grafos-representacion-dfs-bfs/ejemplos/grafos.py).
- Ejercicios: [733](python/grafos-representacion-dfs-bfs/ejercicios/flood-fill_leetcode.py), [200](python/grafos-representacion-dfs-bfs/ejercicios/number-of-islands_leetcode.py), [1971](python/grafos-representacion-dfs-bfs/ejercicios/find-if-path-exists-in-graph_leetcode.py).

### ✅ Manipulación de bits (Bit Manipulation) — completado
- [Teoría](python/manipulacion-de-bits/teoria/manipulacion-de-bits.md) e [implementación](python/manipulacion-de-bits/manipulacion-de-bits.py).
- Ejercicios: [136 — Single Number](python/manipulacion-de-bits/ejercicios/single-number_leetcode.py), [191 — Number of 1 Bits](python/manipulacion-de-bits/ejercicios/number-of-1-bits_leetcode.py), [338 — Counting Bits](python/manipulacion-de-bits/ejercicios/counting-bits_leetcode.py), [190 — Reverse Bits](python/manipulacion-de-bits/ejercicios/reverse-bits_leetcode.py).

### ✅ Dos punteros y ventana deslizante (Two Pointers and Sliding Window) — completado
- [Teoría](python/two-pointers-y-sliding-window/teoria/two-pointers-y-sliding-window.md) e [implementación](python/two-pointers-y-sliding-window/two-pointers-y-sliding-window.py).
- Ejercicios: [344 — Reverse String](python/two-pointers-y-sliding-window/ejercicios/reverse-string_leetcode.py), [167 — Two Sum II](python/two-pointers-y-sliding-window/ejercicios/two-sum-ii_leetcode.py), [3 — Longest Substring Without Repeating Characters](python/two-pointers-y-sliding-window/ejercicios/longest-substring-without-repeating-characters_leetcode.py), [209 — Minimum Size Subarray Sum](python/two-pointers-y-sliding-window/ejercicios/minimum-size-subarray-sum_leetcode.py).

El [generador de temas](scripts/generate_daily_topic.py) crea bases iniciales bajo `python/<tema>/` y conserva los archivos existentes. Su registro de progreso indica temas **inicializados**, no garantiza que el contenido generado esté completo.

## 🧠 Guía rápida de patrones

Las complejidades son orientativas: dependen de las condiciones del problema y de la implementación.

| Si el problema pide... | Patrón sugerido | Complejidad típica |
|---|---|---|
| Buscar en datos ordenados | Búsqueda binaria (Binary Search) | `O(log n)` con acceso aleatorio |
| Subarreglos o subcadenas contiguas | Ventana deslizante (Sliding Window) | `O(n)` cuando se puede actualizar la ventana eficientemente |
| Buscar un par en un arreglo ordenado | Dos punteros (Two Pointers) | `O(n)` |
| Siguiente elemento mayor o menor | Pila monótona (Monotonic Stack) | `O(n)` |
| Los `k` elementos más grandes o pequeños | Montículo (Heap) | `O(n log k)` para un heap de tamaño `k` |
| Camino más corto sin pesos | Búsqueda en anchura (BFS) | `O(V + E)` |
| Camino más corto con pesos no negativos | Dijkstra con montículo (Heap) | `O((V + E) log V)` con las implementaciones habituales |
| Componentes conexas | Búsqueda en profundidad/anchura (DFS/BFS) o conjuntos disjuntos (Union-Find) | DFS/BFS: `O(V + E)`; Union-Find: `O((V + E) α(V))` amortizado |
| Combinaciones o permutaciones | Vuelta atrás (Backtracking) | Depende de la salida; por ejemplo, `O(2ⁿ)` o `O(n!)` |
| Optimización con subproblemas repetidos | Programación dinámica (Dynamic Programming) | Depende del número de estados y transiciones |

## 🤝 Contribuciones

1. Haz un *fork* del repositorio.
2. Organiza los archivos según la estructura del tema: `teoria/`, implementación Python y `ejercicios/`.
3. Abre un *pull request* explicando los cambios, sus complejidades y las pruebas realizadas.
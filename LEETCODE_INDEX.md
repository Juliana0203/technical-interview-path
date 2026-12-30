# Índice de ejercicios LeetCode resueltos en Python

Busca por número, nombre o patrón con `Ctrl+F`. Cada enlace abre la solución
de este repositorio; los ejercicios están agrupados por su carpeta de tema.

Las complejidades describen estas implementaciones bajo las restricciones de
cada problema. Salvo indicación contraria, el espacio es **auxiliar**, sin
contar la entrada ni la salida. Los tiempos con conjuntos o diccionarios son
esperados y suponen hashing eficiente; las operaciones sobre números se
consideran de tamaño acotado.

## Complejidad algorítmica y fundamentos

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 1. Two Sum | Easy | Diccionario de complementos | O(n) esperado / O(n) | [Python](python/complejidad-algoritmica/ejercicios/two-sum_leetcode.py) |
| 125. Valid Palindrome | Easy | Dos punteros desde los extremos | O(n) / O(1) | [Python](python/complejidad-algoritmica/ejercicios/valid-palindrome_leetcode.py) |
| 217. Contains Duplicate | Easy | Conjunto de valores vistos | O(n) esperado / O(n) | [Python](python/complejidad-algoritmica/ejercicios/contains-duplicate_leetcode.py) |
| 242. Valid Anagram | Easy | Conteo de caracteres con `Counter` | O(n) esperado / O(1), alfabeto fijo | [Python](python/complejidad-algoritmica/ejercicios/valid-anagram_leetcode.py) |

## Arrays y vectores dinámicos

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 26. Remove Duplicates from Sorted Array | Easy | Compactación con índice de escritura | O(n) / O(1) | [Python](python/arrays/ejercicios/remove-duplicates-from-sorted-array_leetcode.py) |
| 27. Remove Element | Easy | Compactación en el lugar | O(n) / O(1) | [Python](python/arrays/ejercicios/remove-element_leetcode.py) |
| 238. Product of Array Except Self | Medium | Productos de prefijo y sufijo | O(n) / O(1) auxiliar; O(n) de salida | [Python](python/arrays/ejercicios/product-of-array-except-self_leetcode.py) |

## Sumas prefijas y arreglos de diferencia

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 303. Range Sum Query - Immutable | Easy | Prefijo 1D y consultas inclusivas | Inicialización O(n), consulta O(1) / O(n) | [Python](python/prefix-sum-y-diferencias/ejercicios/range_sum_query_immutable_leetcode.py) |
| 304. Range Sum Query 2D - Immutable | Medium | Prefijo 2D e inclusión-exclusión | Inicialización O(r · c), consulta O(1) / O(r · c) | [Python](python/prefix-sum-y-diferencias/ejercicios/range_sum_query_2d_immutable_leetcode.py) |
| 560. Subarray Sum Equals K | Medium | Prefijos y frecuencias para admitir negativos | O(n) esperado / O(n) | [Python](python/prefix-sum-y-diferencias/ejercicios/subarray_sum_equals_k_leetcode.py) |
| 1109. Corporate Flight Bookings | Medium | Arreglo de diferencia para actualizaciones de rango | O(n + b) / O(n) | [Python](python/prefix-sum-y-diferencias/ejercicios/corporate_flight_bookings_leetcode.py) |

`r` y `c` son las filas y columnas de la matriz; `b` es la cantidad de
reservas. Las consultas de los problemas 303 y 304 usan rangos inclusivos.

## Listas enlazadas

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 19. Remove Nth Node From End of List | Medium | Dos punteros y nodo ficticio | O(n) / O(1) | [Python](python/listas-enlazadas/ejercicios/remove-nth-node-from-end-of-list_leetcode.py) |
| 21. Merge Two Sorted Lists | Easy | Mezcla de listas con nodo ficticio | O(n + m) / O(1) | [Python](python/listas-enlazadas/ejercicios/merge-two-sorted-lists_leetcode.py) |
| 141. Linked List Cycle | Easy | Dos punteros: tortuga y liebre | O(n) / O(1) | [Python](python/listas-enlazadas/ejercicios/linked-list-cycle_leetcode.py) |
| 206. Reverse Linked List | Easy | Inversión iterativa de enlaces | O(n) / O(1) | [Python](python/listas-enlazadas/ejercicios/reverse-linked-list_leetcode.py) |

## Pilas y colas

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 20. Valid Parentheses | Easy | Pila de delimitadores | O(n) / O(n) | [Python](python/pilas-y-colas/ejercicios/valid-parentheses_leetcode.py) |
| 150. Evaluate Reverse Polish Notation | Medium | Pila de operandos | O(n) / O(n) | [Python](python/pilas-y-colas/ejercicios/evaluate-reverse-polish-notation_leetcode.py) |
| 155. Min Stack | Medium | Pila con mínimo acumulado | O(1) amortizado por operación / O(n) de almacenamiento | [Python](python/pilas-y-colas/ejercicios/min-stack_leetcode.py) |

## Tablas hash

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 49. Group Anagrams | Medium | Agrupar por frecuencias de 26 letras | O(n + L) esperado / O(n), incluidos grupos | [Python](python/tablas-hash/ejercicios/group-anagrams_leetcode.py) |
| 205. Isomorphic Strings | Easy | Correspondencia bidireccional con diccionarios | O(n) esperado / O(d) | [Python](python/tablas-hash/ejercicios/isomorphic-strings_leetcode.py) |
| 383. Ransom Note | Easy | Conteo de frecuencias con `Counter` | O(n + m) esperado / O(d) | [Python](python/tablas-hash/ejercicios/ransom-note_leetcode.py) |

En el problema 49, `n` es el número de cadenas y `L` la suma de sus longitudes;
en los problemas 205 y 383, `d` es el número de caracteres distintos.

## Conjuntos

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 128. Longest Consecutive Sequence | Medium | Conjunto e inicio de cada secuencia | O(n) esperado / O(n) | [Python](python/conjuntos/ejercicios/longest-consecutive-sequence_leetcode.py) |
| 202. Happy Number | Easy | Conjunto de estados para detectar ciclos | O(d) esperado / O(d), con `d` dígitos de entrada | [Python](python/conjuntos/ejercicios/happy-number_leetcode.py) |
| 349. Intersection of Two Arrays | Easy | Intersección de conjuntos | O(n + m) esperado / O(n + m) | [Python](python/conjuntos/ejercicios/intersection-of-two-arrays_leetcode.py) |

## Búsqueda binaria

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 33. Search in Rotated Sorted Array | Medium | Búsqueda binaria en mitad ordenada | O(log n) / O(1) | [Python](python/busqueda-binaria/ejercicios/search-in-rotated-sorted-array_leetcode.py) |
| 35. Search Insert Position | Easy | Búsqueda binaria del límite inferior | O(log n) / O(1) | [Python](python/busqueda-binaria/ejercicios/search-insert-position_leetcode.py) |
| 704. Binary Search | Easy | Búsqueda binaria iterativa | O(log n) / O(1) | [Python](python/busqueda-binaria/ejercicios/binary-search_leetcode.py) |

## Búsqueda binaria en el espacio de respuestas y `bisect`

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 69. Sqrt(x) | Easy | Búsqueda binaria del mayor entero cuyo cuadrado cabe | O(log(x + 1)) / O(1) | [Python](python/busqueda-binaria-espacio-respuestas/ejercicios/sqrt_x_leetcode.py) |
| 875. Koko Eating Bananas | Medium | Búsqueda binaria de velocidad mínima factible | O(n log M) / O(1) | [Python](python/busqueda-binaria-espacio-respuestas/ejercicios/koko_eating_bananas_leetcode.py) |
| 1011. Capacity To Ship Packages Within D Days | Medium | Búsqueda binaria de capacidad y simulación greedy | O(n log S) / O(1) | [Python](python/busqueda-binaria-espacio-respuestas/ejercicios/capacity_to_ship_packages_within_d_days_leetcode.py) |
| 1482. Minimum Number of Days to Make m Bouquets | Medium | Búsqueda binaria del primer día factible | O(n log D) / O(1) | [Python](python/busqueda-binaria-espacio-respuestas/ejercicios/minimum_number_of_days_to_make_m_bouquets_leetcode.py) |

`M` es la pila más grande, `S` la suma de los pesos y `D` el rango de días
de floración. Las búsquedas de `bisect` en listas ordenadas son O(log n);
insertar en una lista con `insort` puede requerir O(n) por el desplazamiento.

## Manipulación de bits

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 136. Single Number | Easy | XOR cancela los valores duplicados | O(n) / O(1) | [Python](python/manipulacion-de-bits/ejercicios/single-number_leetcode.py) |
| 190. Reverse Bits | Easy | Desplazamientos sobre 32 bits | O(1) / O(1), ancho fijo | [Python](python/manipulacion-de-bits/ejercicios/reverse-bits_leetcode.py) |
| 191. Number of 1 Bits | Easy | Kernighan: retirar el bit activo inferior | O(p) / O(1), con `p` bits activos | [Python](python/manipulacion-de-bits/ejercicios/number-of-1-bits_leetcode.py) |
| 338. Counting Bits | Easy | Programación dinámica y operación AND | O(n) / O(n), incluida la salida | [Python](python/manipulacion-de-bits/ejercicios/counting-bits_leetcode.py) |

## Pila y cola monótonas

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 402. Remove K Digits | Medium | Pila creciente y selección voraz | O(n) / O(n), incluida la salida | [Python](python/monotonic-stack-y-queue/ejercicios/remove_k_digits_leetcode.py) |
| 496. Next Greater Element I | Easy | Pila decreciente y diccionario | O(n + m) esperado / O(n) | [Python](python/monotonic-stack-y-queue/ejercicios/next_greater_element_i_leetcode.py) |
| 739. Daily Temperatures | Medium | Pila de índices pendientes | O(n) / O(n) | [Python](python/monotonic-stack-y-queue/ejercicios/daily_temperatures_leetcode.py) |
| 1438. Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit | Medium | Ventana con deques de mínimo y máximo | O(n) / O(n) | [Python](python/monotonic-stack-y-queue/ejercicios/longest_continuous_subarray_with_absolute_diff_less_than_or_equal_to_limit_leetcode.py) |

En el problema 496, `n` y `m` son las longitudes de `nums2` y `nums1`.

## Dos punteros y ventana deslizante

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 3. Longest Substring Without Repeating Characters | Medium | Ventana variable y últimas posiciones | O(n) esperado / O(d), caracteres distintos | [Python](python/two-pointers-y-sliding-window/ejercicios/longest-substring-without-repeating-characters_leetcode.py) |
| 167. Two Sum II - Input Array Is Sorted | Medium | Dos punteros sobre lista ordenada | O(n) / O(1) | [Python](python/two-pointers-y-sliding-window/ejercicios/two-sum-ii_leetcode.py) |
| 209. Minimum Size Subarray Sum | Medium | Ventana variable con valores positivos | O(n) / O(1) | [Python](python/two-pointers-y-sliding-window/ejercicios/minimum-size-subarray-sum_leetcode.py) |
| 344. Reverse String | Easy | Dos punteros e intercambio en el lugar | O(n) / O(1) | [Python](python/two-pointers-y-sliding-window/ejercicios/reverse-string_leetcode.py) |

## Árboles binarios y BST

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 98. Validate Binary Search Tree | Medium | Recorrido inorder con pila | O(n) / O(h) | [Python](python/arboles-binarios-y-bst/ejercicios/validate-binary-search-tree_leetcode.py) |
| 104. Maximum Depth of Binary Tree | Easy | DFS iterativo con profundidad | O(n) / O(n) peor caso | [Python](python/arboles-binarios-y-bst/ejercicios/maximum-depth-of-binary-tree_leetcode.py) |
| 700. Search in a Binary Search Tree | Easy | Búsqueda iterativa en BST | O(h) / O(1) | [Python](python/arboles-binarios-y-bst/ejercicios/search-in-a-binary-search-tree_leetcode.py) |

`h` es la altura del árbol: puede ser O(log n) si está balanceado u O(n) si
está degenerado.

## Recorridos de árboles: DFS y BFS

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 102. Binary Tree Level Order Traversal | Medium | BFS con cola por niveles | O(n) / O(w) | [Python](python/recorridos-arboles-dfs-bfs/ejercicios/binary_tree_level_order_traversal_leetcode.py) |
| 144. Binary Tree Preorder Traversal | Easy | DFS iterativo con pila | O(n) / O(h) | [Python](python/recorridos-arboles-dfs-bfs/ejercicios/binary_tree_preorder_traversal_leetcode.py) |
| 145. Binary Tree Postorder Traversal | Easy | DFS iterativo con nodos marcados | O(n) / O(h) | [Python](python/recorridos-arboles-dfs-bfs/ejercicios/binary_tree_postorder_traversal_leetcode.py) |
| 199. Binary Tree Right Side View | Medium | BFS con último nodo de cada nivel | O(n) / O(w) | [Python](python/recorridos-arboles-dfs-bfs/ejercicios/binary_tree_right_side_view_leetcode.py) |

`h` es la altura del árbol y `w` su ancho máximo; el espacio excluye la salida.

## Árboles AVL, balance y validación de BST

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 98. Validate Binary Search Tree | Medium | DFS con límites de ancestros | O(n) / O(h) | [Python](python/arboles-balanceados-avl-bst/ejercicios/validate_binary_search_tree_leetcode.py) |
| 108. Convert Sorted Array to Binary Search Tree | Easy | División por punto medio | O(n) / O(log n), más O(n) de salida | [Python](python/arboles-balanceados-avl-bst/ejercicios/convert_sorted_array_to_binary_search_tree_leetcode.py) |
| 110. Balanced Binary Tree | Easy | Postorder iterativo con alturas | O(n) / O(h) | [Python](python/arboles-balanceados-avl-bst/ejercicios/balanced_binary_tree_leetcode.py) |
| 230. Kth Smallest Element in a BST | Medium | Inorder iterativo hasta el rango k | O(h + k) / O(h) | [Python](python/arboles-balanceados-avl-bst/ejercicios/kth_smallest_element_in_a_bst_leetcode.py) |

`h` es la altura; el ejercicio 98 presenta una variante distinta de la
solución de la sección de BST. El espacio excluye la salida salvo indicación.

## Ordenamiento clásico

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 75. Sort Colors | Medium | Partición en tres vías | O(n) / O(1) | [Python](python/algoritmos-ordenamiento-clasicos/ejercicios/sort_colors_leetcode.py) |
| 88. Merge Sorted Array | Easy | Mezcla desde el final | O(m + n) / O(1) | [Python](python/algoritmos-ordenamiento-clasicos/ejercicios/merge_sorted_array_leetcode.py) |
| 912. Sort an Array | Medium | Merge Sort iterativo | O(n log n) / O(n) | [Python](python/algoritmos-ordenamiento-clasicos/ejercicios/sort_an_array_leetcode.py) |
| 1122. Relative Sort Array | Easy | Conteo de frecuencias | O(n + m + K) / O(K) | [Python](python/algoritmos-ordenamiento-clasicos/ejercicios/relative_sort_array_leetcode.py) |

En 1122, `n` y `m` son las longitudes de `arr1` y `arr2`, y `K = 1001`;
el espacio excluye la lista de salida.

## Quickselect y Top-K

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 215. Kth Largest Element in an Array | Medium | Quickselect aleatorizado, tres vías | O(n) esperado, O(n²) peor / O(n) | [Python](python/ordenamiento-y-busqueda-top-k/ejercicios/kth_largest_element_in_an_array_leetcode.py) |
| 347. Top K Frequent Elements | Medium | Frecuencias y cubetas | O(n) esperado / O(n) | [Python](python/ordenamiento-y-busqueda-top-k/ejercicios/top_k_frequent_elements_leetcode.py) |
| 703. Kth Largest Element in a Stream | Easy | Min-heap de tamaño k | Inicialización O(n log(k + 1)), `add` O(log(k + 1)) / O(k) | [Python](python/ordenamiento-y-busqueda-top-k/ejercicios/kth_largest_element_in_a_stream_leetcode.py) |
| 973. K Closest Points to Origin | Medium | Max-heap de tamaño k | O(n log(k + 1)) para k >= 1 / O(k) | [Python](python/ordenamiento-y-busqueda-top-k/ejercicios/k_closest_points_to_origin_leetcode.py) |

El problema 973 valida las coordenadas en O(n), incluso para k = 0. Los
problemas 215 y 703 también aparecen con otra implementación en la sección
de heaps. Las complejidades excluyen la salida salvo indicación contraria.

## Heaps y colas de prioridad

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 215. Kth Largest Element in an Array | Medium | Min-heap de tamaño `k` | O(n log(k + 1)) / O(k) | [Python](python/heaps-y-priority-queues/ejercicios/kth-largest-element-in-an-array_leetcode.py) |
| 703. Kth Largest Element in a Stream | Easy | Min-heap de tamaño `k` | Inicio: O(n log(k + 1)); `add`: O(log(k + 1)) / O(k) de almacenamiento | [Python](python/heaps-y-priority-queues/ejercicios/kth-largest-element-in-a-stream_leetcode.py) |
| 1046. Last Stone Weight | Easy | Max-heap mediante valores negados | O(n log(n + 1)) / O(n) | [Python](python/heaps-y-priority-queues/ejercicios/last-stone-weight_leetcode.py) |

## Intervalos y Sweep Line

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 56. Merge Intervals | Medium | Ordenar por inicio y fusionar | O(n log n) / O(n) | [Python](python/intervalos-y-sweep-line/ejercicios/merge_intervals_leetcode.py) |
| 57. Insert Interval | Medium | Recorrido lineal en tres fases | O(n) / O(n), incluida la salida | [Python](python/intervalos-y-sweep-line/ejercicios/insert_interval_leetcode.py) |
| 435. Non-overlapping Intervals | Medium | Greedy por final más temprano | O(n log n) / O(n) | [Python](python/intervalos-y-sweep-line/ejercicios/non_overlapping_intervals_leetcode.py) |
| 986. Interval List Intersections | Medium | Dos punteros sobre listas ordenadas | O(m + n) / O(1) auxiliar | [Python](python/intervalos-y-sweep-line/ejercicios/interval_list_intersections_leetcode.py) |

El problema 986 usa O(r) para almacenar `r` intervalos de salida; `m` y `n`
son las longitudes de las listas de entrada. El problema 435 permite que los
intervalos se toquen sin considerarlos solapados.

## Grafos, DFS y BFS

| # y nombre del problema | Dificultad | Patrón / enfoque | Tiempo / espacio | Solución |
|---|---|---|---|---|
| 200. Number of Islands | Medium | DFS iterativo sobre cuadrícula | O(f · c) / O(f · c) | [Python](python/grafos-representacion-dfs-bfs/ejercicios/number-of-islands_leetcode.py) |
| 733. Flood Fill | Easy | BFS sobre píxeles conectados | O(f · c) / O(f · c) | [Python](python/grafos-representacion-dfs-bfs/ejercicios/flood-fill_leetcode.py) |
| 1971. Find if Path Exists in Graph | Easy | BFS con lista de adyacencia | O(V + E) / O(V + E) | [Python](python/grafos-representacion-dfs-bfs/ejercicios/find-if-path-exists-in-graph_leetcode.py) |

`f` y `c` son filas y columnas; `V` y `E` son vértices y aristas. Los
problemas 200 y 733 modifican la cuadrícula de entrada.

## Añadir ejercicios

Al incorporar una solución nueva, agrega una fila en la tabla de su tema o
crea una sección con las mismas columnas. Indica el número y nombre,
dificultad, enfoque, complejidad de la implementación y enlace relativo al
archivo Python.

# 🐍 Estructuras de Datos y Algoritmos en Python

Repositorio de estudio estructurado, modular y práctico sobre **estructuras de datos, algoritmos y patrones de resolución de problemas** en **Python**.

Está pensado como una guía de referencia para **estudiantes universitarios** que estén cursando materias de algoritmos y estructuras de datos o preparándose para **entrevistas técnicas de ingeniería de software**.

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

## 🗺️ Mapa de estudio

**Disponible** indica que ya hay material de estudio; no implica que todos sus archivos cumplan todavía el formato completo. **Completado** identifica los temas desarrollados; **pendiente** indica que aún falta abordarlos como tema de la ruta. El detalle y los enlaces a archivos están en el [índice de estudio](#índice-de-estudio-de-python).

### Fase 1: Fundamentos y estructuras lineales

| # | Tema | Estado |
|---:|---|---|
| 01 | [Notación Big O y complejidad](python/complejidad-algoritmica/) | Disponible |
| 02 | [Arrays y vectores dinámicos](python/arrays/) | Disponible |
| 03 | [Listas enlazadas](python/listas-enlazadas/) | Disponible |
| 04 | [Pilas y colas](python/pilas-y-colas/) | Disponible |
| 05 | [Tablas hash](python/tablas-hash/) y [conjuntos](python/conjuntos/) | Disponible |
| 06 | [Búsqueda binaria](python/busqueda-binaria/) | Disponible |

### Fase 2: Bits y patrones sobre arreglos

| # | Tema | Estado |
|---:|---|---|
| 07 | [Manipulación de bits](python/manipulacion-de-bits/) | Completado |
| 08 | [Two Pointers y Sliding Window](python/two-pointers-y-sliding-window/) | Completado |
| 09 | Prefix Sum y arreglos de diferencia | Pendiente |
| 10 | Búsqueda binaria en el espacio de respuestas | Pendiente |
| 11 | Monotonic Stack y Monotonic Queue | Pendiente |

### Fase 3: Árboles, heaps y ordenamiento

| # | Tema | Estado |
|---:|---|---|
| 12 | [Árboles binarios y BST](python/arboles-binarios-y-bst/) | Completado |
| 13 | Recorridos en árboles: DFS y BFS | Pendiente |
| 14 | Árboles balanceados y validación | Pendiente |
| 15 | [Heaps y colas de prioridad](python/heaps-y-priority-queues/) | Completado |
| 16 | Algoritmos de ordenamiento clásicos | Pendiente |
| 17 | Quickselect y problemas Top-K | Pendiente |
| 18 | Intervalos y Sweep Line | Pendiente |

### Fase 4: Grafos, tries y recursividad

| # | Tema | Estado |
|---:|---|---|
| 19 | [Grafos: representación, BFS y DFS](python/grafos-representacion-dfs-bfs/) | Completado |
| 20 | Detección de ciclos y grafos bipartitos | Pendiente |
| 21 | Orden topológico | Pendiente |
| 22 | Union-Find | Pendiente |
| 23 | Caminos más cortos | Pendiente |
| 24 | Árbol de expansión mínima | Pendiente |
| 25 | Tries | Pendiente |
| 26 | Strings y hashing | Pendiente |
| 27 | Recursividad y memoización | Pendiente |
| 28 | Backtracking y combinatoria | Pendiente |

### Fase 5: Programación dinámica y estructuras avanzadas

| # | Tema | Estado |
|---:|---|---|
| 29 | Programación dinámica 1D | Pendiente |
| 30 | Programación dinámica: Knapsack | Pendiente |
| 31 | Programación dinámica 2D: grids y strings | Pendiente |
| 32 | Programación dinámica sobre árboles | Pendiente |
| 33 | Algoritmos voraces (Greedy) | Pendiente |
| 34 | Matemática y teoría de números | Pendiente |
| 35 | Fenwick Tree | Pendiente |
| 36 | Segment Tree | Pendiente |

## Índice de estudio de Python

### Complejidad algorítmica — material existente
- [Teoría](python/complejidad-algoritmica/teoria/complejidad-algoritmica.md) y [referencia gráfica](python/complejidad-algoritmica/recursos/big-o-cheatsheet.pdf)
- Ejercicios: [Contains Duplicate](python/complejidad-algoritmica/ejercicios/contains-duplicate_leetcode.py), [Two Sum](python/complejidad-algoritmica/ejercicios/two-sum_leetcode.py), [Valid Anagram](python/complejidad-algoritmica/ejercicios/valid-anagram_leetcode.py), [Valid Palindrome](python/complejidad-algoritmica/ejercicios/valid-palindrome_leetcode.py).

### Estructuras de datos — guía general
- [Introducción a estructuras de datos](python/estructuras-de-datos/teoria/estructuras-de-datos.md). Los temas específicos se encuentran a continuación.

### Arrays — material existente
- [Teoría](python/arrays/teoria/arrays.md), [array dinámico](python/arrays/arrays.py) y [ejemplo con listas](python/arrays/ejemplos/listas.py).
- Ejercicios: [27](python/arrays/ejercicios/remove-element_leetcode.py), [26](python/arrays/ejercicios/remove-duplicates-from-sorted-array_leetcode.py), [238](python/arrays/ejercicios/product-of-array-except-self_leetcode.py).

### Tablas hash — material existente
- [Teoría](python/tablas-hash/teoria/tablas-hash.md) e [implementación existente](python/tablas-hash/tablas-hash.py).
- Ejercicios: [383](python/tablas-hash/ejercicios/ransom-note_leetcode.py), [205](python/tablas-hash/ejercicios/isomorphic-strings_leetcode.py), [49](python/tablas-hash/ejercicios/group-anagrams_leetcode.py).

### Pilas y colas — material existente
- [Teoría](python/pilas-y-colas/teoria/pilas-y-colas.md) e [implementación](python/pilas-y-colas/pilas-y-colas.py).
- Ejercicios: [20](python/pilas-y-colas/ejercicios/valid-parentheses_leetcode.py), [155](python/pilas-y-colas/ejercicios/min-stack_leetcode.py), [150](python/pilas-y-colas/ejercicios/evaluate-reverse-polish-notation_leetcode.py).

### Conjuntos — completado
- [Teoría](python/conjuntos/teoria/conjuntos.md), [implementación](python/conjuntos/conjuntos.py) y [ejemplo](python/conjuntos/ejemplos/conjuntos.py).
- Ejercicios: [349](python/conjuntos/ejercicios/intersection-of-two-arrays_leetcode.py), [202](python/conjuntos/ejercicios/happy-number_leetcode.py), [128](python/conjuntos/ejercicios/longest-consecutive-sequence_leetcode.py).

### Búsqueda binaria — material existente
- [Teoría](python/busqueda-binaria/teoria/busqueda-binaria.md) e [implementaciones iterativa y recursiva](python/busqueda-binaria/busqueda-binaria.py).
- Ejercicios: [704](python/busqueda-binaria/ejercicios/binary-search_leetcode.py), [35](python/busqueda-binaria/ejercicios/search-insert-position_leetcode.py), [33](python/busqueda-binaria/ejercicios/search-in-rotated-sorted-array_leetcode.py).

### Listas enlazadas — material existente
- [Teoría](python/listas-enlazadas/teoria/listas-enlazadas.md), [implementación](python/listas-enlazadas/listas-enlazadas.py) y [ejemplo](python/listas-enlazadas/ejemplos/listas-enlazadas.py).
- Ejercicios: [Linked List Cycle](python/listas-enlazadas/ejercicios/linked-list-cycle_leetcode.py), [Merge Two Sorted Lists](python/listas-enlazadas/ejercicios/merge-two-sorted-lists_leetcode.py), [Remove Nth Node From End of List](python/listas-enlazadas/ejercicios/remove-nth-node-from-end-of-list_leetcode.py), [Reverse Linked List](python/listas-enlazadas/ejercicios/reverse-linked-list_leetcode.py).

### Árboles binarios y BST — completado
- [Teoría](python/arboles-binarios-y-bst/teoria/arboles-binarios-y-bst.md), [implementación](python/arboles-binarios-y-bst/arboles-binarios-y-bst.py) y [ejemplo](python/arboles-binarios-y-bst/ejemplos/arboles-binarios.py).
- Ejercicios: [104](python/arboles-binarios-y-bst/ejercicios/maximum-depth-of-binary-tree_leetcode.py), [700](python/arboles-binarios-y-bst/ejercicios/search-in-a-binary-search-tree_leetcode.py), [98](python/arboles-binarios-y-bst/ejercicios/validate-binary-search-tree_leetcode.py).

### Heaps y colas de prioridad — completado
- [Teoría](python/heaps-y-priority-queues/teoria/heaps-y-priority-queues.md), [implementación](python/heaps-y-priority-queues/heaps-y-priority-queues.py) y [ejemplo](python/heaps-y-priority-queues/ejemplos/heaps.py).
- Ejercicios: [1046](python/heaps-y-priority-queues/ejercicios/last-stone-weight_leetcode.py), [215](python/heaps-y-priority-queues/ejercicios/kth-largest-element-in-an-array_leetcode.py), [703](python/heaps-y-priority-queues/ejercicios/kth-largest-element-in-a-stream_leetcode.py).

### Grafos — completado
- [Teoría](python/grafos-representacion-dfs-bfs/teoria/grafos-representacion-dfs-bfs.md), [implementación](python/grafos-representacion-dfs-bfs/grafos-representacion-dfs-bfs.py) y [ejemplo](python/grafos-representacion-dfs-bfs/ejemplos/grafos.py).
- Ejercicios: [733](python/grafos-representacion-dfs-bfs/ejercicios/flood-fill_leetcode.py), [200](python/grafos-representacion-dfs-bfs/ejercicios/number-of-islands_leetcode.py), [1971](python/grafos-representacion-dfs-bfs/ejercicios/find-if-path-exists-in-graph_leetcode.py).

### ✅ Manipulación de bits — completado
- [Teoría](python/manipulacion-de-bits/teoria/manipulacion-de-bits.md) e [implementación](python/manipulacion-de-bits/manipulacion-de-bits.py).
- Ejercicios: [136 — Single Number](python/manipulacion-de-bits/ejercicios/single-number_leetcode.py), [191 — Number of 1 Bits](python/manipulacion-de-bits/ejercicios/number-of-1-bits_leetcode.py), [338 — Counting Bits](python/manipulacion-de-bits/ejercicios/counting-bits_leetcode.py), [190 — Reverse Bits](python/manipulacion-de-bits/ejercicios/reverse-bits_leetcode.py).

### ✅ Two Pointers y Sliding Window — completado
- [Teoría](python/two-pointers-y-sliding-window/teoria/two-pointers-y-sliding-window.md) e [implementación](python/two-pointers-y-sliding-window/two-pointers-y-sliding-window.py).
- Ejercicios: [344 — Reverse String](python/two-pointers-y-sliding-window/ejercicios/reverse-string_leetcode.py), [167 — Two Sum II](python/two-pointers-y-sliding-window/ejercicios/two-sum-ii_leetcode.py), [3 — Longest Substring Without Repeating Characters](python/two-pointers-y-sliding-window/ejercicios/longest-substring-without-repeating-characters_leetcode.py), [209 — Minimum Size Subarray Sum](python/two-pointers-y-sliding-window/ejercicios/minimum-size-subarray-sum_leetcode.py).

El [generador de temas](scripts/generate_daily_topic.py) crea bases iniciales bajo `python/<tema>/` y conserva los archivos existentes. Su registro de progreso indica temas **inicializados**, no garantiza que el contenido generado esté completo.

## 🧠 Guía rápida de patrones

Las complejidades son orientativas: dependen de las condiciones del problema y de la implementación.

| Si el problema pide... | Patrón sugerido | Complejidad típica |
|---|---|---|
| Buscar en datos ordenados | Búsqueda binaria | `O(log n)` con acceso aleatorio |
| Subarreglos o subcadenas contiguas | Sliding Window | `O(n)` cuando se puede actualizar la ventana eficientemente |
| Buscar un par en un arreglo ordenado | Two Pointers | `O(n)` |
| Siguiente elemento mayor o menor | Monotonic Stack | `O(n)` |
| Los `k` elementos más grandes o pequeños | Heap | `O(n log k)` para un heap de tamaño `k` |
| Camino más corto sin pesos | BFS | `O(V + E)` |
| Camino más corto con pesos no negativos | Dijkstra con heap | `O((V + E) log V)` con las implementaciones habituales |
| Componentes conexas | DFS/BFS o Union-Find | DFS/BFS: `O(V + E)`; Union-Find: `O((V + E) α(V))` amortizado |
| Combinaciones o permutaciones | Backtracking | Depende de la salida; por ejemplo, `O(2ⁿ)` o `O(n!)` |
| Optimización con subproblemas repetidos | Programación dinámica | Depende del número de estados y transiciones |

## 🤝 Contribuciones

1. Haz un *fork* del repositorio.
2. Organiza los archivos según la estructura del tema: `teoria/`, implementación Python y `ejercicios/`.
3. Abre un *pull request* explicando los cambios, sus complejidades y las pruebas realizadas.
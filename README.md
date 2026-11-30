# 🚀 Engineering Career & Technical Interview Mastery

¡Bienvenida a mi repositorio de preparación técnica! Este espacio documenta mi camino, proyectos y evolución en Ciencias de la Computación, Algoritmos y Desarrollo de Software. 

Mi ruta está basada en el currículo de ingeniería de sistemas y el popular plan de estudio [coding-interview-university](https://github.com/jwasham/coding-interview-university), complementado con práctica constante en Python [practice-python](https://github.com/jwasham/practice-python) y arquitectura de software en Java.

---

## 🛠️ Stack Tecnológico y Enfoque

Para mantener un perfil técnico versátil y competitivo, divido mi enfoque en dos pilares fundamentales:
1. **Python:** Utilizado exclusivamente para la resolución de retos algorítmicos en LeetCode, optimización de estructuras de datos y lógica matemática.
2. **Java:** Utilizado para la ingeniería de software, principios de diseño (SOLID), patrones y desarrollo backend/estructuras orientadas a objetos.

---

## 📂 Estructura del Repositorio

Los materiales de Python están organizados por tema:

```text
python/
└── <tema>/
    ├── teoria/<tema>.md          # Guía del tema, cuando existe
    ├── <tema>.py                 # Implementación, cuando existe
    ├── ejercicios/               # Problemas de práctica *_leetcode.py
    ├── ejemplos/                 # Fragmentos demostrativos adicionales
    └── recursos/                 # Material complementario
```

Las carpetas `ejemplos/` y `recursos/` aparecen solo cuando hay material de ese tipo. No todos los temas tienen todavía una guía completa, implementación o ejercicios; los fragmentos de ejemplo no sustituyen una implementación desde cero.
Los materiales anteriores se han conservado: su contenido, formato y soluciones aún pueden requerir revisión para cumplir todos los estándares del repositorio.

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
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
- Pendiente: ejercicios de LeetCode.

### Tablas hash — material existente
- [Teoría](python/tablas-hash/teoria/tablas-hash.md) e [implementación existente](python/tablas-hash/tablas-hash.py).
- Pendiente: revisar y completar la implementación y agregar ejercicios.

### Pilas y colas — material existente
- [Teoría](python/pilas-y-colas/teoria/pilas-y-colas.md) e [implementación](python/pilas-y-colas/pilas-y-colas.py).
- Pendiente: ejercicios de LeetCode.

### Conjuntos — ejemplo inicial
- [Ejemplo](python/conjuntos/ejemplos/conjuntos.py). Pendientes: teoría, implementación y ejercicios.

### Búsqueda binaria — material existente
- [Teoría](python/busqueda-binaria/teoria/busqueda-binaria.md) e [implementaciones iterativa y recursiva](python/busqueda-binaria/busqueda-binaria.py).
- Pendiente: ejercicios de LeetCode.

### Listas enlazadas — material existente
- [Teoría](python/listas-enlazadas/teoria/listas-enlazadas.md), [implementación](python/listas-enlazadas/listas-enlazadas.py) y [ejemplo](python/listas-enlazadas/ejemplos/listas-enlazadas.py).
- Ejercicios: [Linked List Cycle](python/listas-enlazadas/ejercicios/linked-list-cycle_leetcode.py), [Merge Two Sorted Lists](python/listas-enlazadas/ejercicios/merge-two-sorted-lists_leetcode.py), [Remove Nth Node From End of List](python/listas-enlazadas/ejercicios/remove-nth-node-from-end-of-list_leetcode.py), [Reverse Linked List](python/listas-enlazadas/ejercicios/reverse-linked-list_leetcode.py).

### Árboles binarios y BST — ejemplo inicial
- [Ejemplo de árbol binario](python/arboles-binarios-y-bst/ejemplos/arboles-binarios.py). Pendientes: teoría, implementación y ejercicios.

### Heaps y colas de prioridad — ejemplo inicial
- [Ejemplo con `heapq`](python/heaps-y-priority-queues/ejemplos/heaps.py). Pendientes: teoría, implementación y ejercicios.

### Grafos — ejemplo inicial
- [Ejemplo de representación](python/grafos-representacion-dfs-bfs/ejemplos/grafos.py). Pendientes: teoría, implementación y ejercicios.

### ✅ Manipulación de bits — completado
- [Teoría](python/manipulacion-de-bits/teoria/manipulacion-de-bits.md) e [implementación](python/manipulacion-de-bits/manipulacion-de-bits.py).
- Ejercicios: [136 — Single Number](python/manipulacion-de-bits/ejercicios/single-number_leetcode.py), [191 — Number of 1 Bits](python/manipulacion-de-bits/ejercicios/number-of-1-bits_leetcode.py), [338 — Counting Bits](python/manipulacion-de-bits/ejercicios/counting-bits_leetcode.py), [190 — Reverse Bits](python/manipulacion-de-bits/ejercicios/reverse-bits_leetcode.py).

### ✅ Two Pointers y Sliding Window — completado
- [Teoría](python/two-pointers-y-sliding-window/teoria/two-pointers-y-sliding-window.md) e [implementación](python/two-pointers-y-sliding-window/two-pointers-y-sliding-window.py).
- Ejercicios: [344 — Reverse String](python/two-pointers-y-sliding-window/ejercicios/reverse-string_leetcode.py), [167 — Two Sum II](python/two-pointers-y-sliding-window/ejercicios/two-sum-ii_leetcode.py), [3 — Longest Substring Without Repeating Characters](python/two-pointers-y-sliding-window/ejercicios/longest-substring-without-repeating-characters_leetcode.py), [209 — Minimum Size Subarray Sum](python/two-pointers-y-sliding-window/ejercicios/minimum-size-subarray-sum_leetcode.py).

El [generador de temas](scripts/generate_daily_topic.py) crea bases iniciales bajo `python/<tema>/` y conserva los archivos existentes. Su registro de progreso indica temas **inicializados**, no garantiza que el contenido generado esté completo.
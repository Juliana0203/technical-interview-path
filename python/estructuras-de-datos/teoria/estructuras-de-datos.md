# Estructuras de datos (Data Structures) en Python

**Idea central:** Las estructuras de datos organizan información para consultarla
y modificarla. Su costo varía: en Python, acceder a una lista por índice cuesta
O(1), mientras buscar un valor en ella cuesta O(n).

Las estructuras de datos son formas especializadas de organizar, gestionar y almacenar datos en la memoria de un computador de manera eficiente, permitiendo realizar operaciones de búsqueda, inserción y eliminación con el menor costo posible.

---

## 1. Estructuras de datos lineales en Python
Los elementos se encuentran secuencialmente, uno tras otro. Cada elemento (excepto el primero y el último) tiene un único predecesor y un único sucesor.

### A. Arrays (arreglos) y listas en Python
* **Qué son:** Una colección de elementos almacenados en **posiciones de memoria contiguas**.
* **Ventajas:** Acceso directo e inmediato a cualquier elemento mediante su índice.
* **Desventajas:** Su tamaño es estático (en lenguajes como Java o C++) o requiere redimensionamiento dinámico costoso (como en Python). Insertar o eliminar elementos en el medio requiere desplazar los demás.
* **Complejidades en Python (Listas):**
  * Acceso por índice: $O(1)$
  * Búsqueda por valor: $O(N)$
  * Inserción/Eliminación al final (`append`/`pop`): $O(1)$ amortizado
  * Inserción/Eliminación al inicio o medio (`insert`/`pop(0)`): $O(N)$

### B. Hash Tables (tablas hash y diccionarios) en Python
* **Qué son:** Estructuras que almacenan datos en formato **Clave-Valor (Key-Value)** utilizando una función hash para calcular la posición en memoria donde se guardará el valor.
* **Ventajas:** Búsquedas, inserciones y eliminaciones ultra rápidas en tiempo constante promedio.
* **Complejidades:**
  * Búsqueda / Inserción / Eliminación: $O(1)$ (en el peor caso por colisiones graves: $O(N)$).

### C. Linked Lists (listas enlazadas) en Python
* **Qué son:** Secuencia de nodos donde cada nodo contiene un valor y un **puntero (referencia)** al siguiente nodo (y opcionalmente al anterior en listas doblemente enlazadas). No requieren memoria contigua.
* **Ventajas:** Inserciones y eliminaciones muy eficientes $O(1)$ si ya tienes la referencia al nodo, ya que solo cambias punteros sin mover bloques de memoria.
* **Desventajas:** No hay acceso aleatorio; para buscar un elemento hay que recorrer la lista secuencialmente desde la cabeza ($O(N)$).

### D. Stacks (pilas) y Queues (colas) en Python
* **Stacks (Pilas):** Siguen el principio **LIFO** (*Last In, First Out* — El último en entrar es el primero en salir). Piensa en una pila de platos. Operaciones principales: `push` (añadir) y `pop` (sacar) en $O(1)$.
* **Queues (Colas):** Siguen el principio **FIFO** (*First In, First Out* — El primero en entrar es el primero en salir). Piensa en una fila de personas en el banco. Operaciones principales: `enqueue` (entrar) y `dequeue` (salir) en $O(1)$ si se usan estructuras adecuadas (como `collections.deque` en Python).

---

## 2. Estructuras de datos no lineales en Python
Los elementos no están organizados de forma secuencial, sino jerárquica o en red, donde un elemento puede conectarse a múltiples elementos.

### A. Trees (árboles) en Python
* **Qué son:** Estructuras jerárquicas compuestas por un **Nodo Raíz (Root)** y ramas de subnodos hijos. 
* **Binary Trees (Árboles Binarios):** Cada nodo tiene a lo sumo dos hijos (izquierdo y derecho).
* **Binary Search Trees (BST - Árboles de Búsqueda Binaria):** Un árbol binario especial donde el hijo izquierdo es menor que el nodo padre, y el hijo derecho es mayor. Esto permite búsquedas eficientes en $O(\log N)$ si el árbol está balanceado.

### B. Heaps (montículos y colas de prioridad) en Python
* **Qué son:** Árboles binarios completos que satisfacen la propiedad de orden de heap: 
  * *Max-Heap:* El padre es siempre mayor o igual que sus hijos (el mayor está en la raíz).
  * *Min-Heap:* El padre es siempre menor o igual que sus hijos (el menor está en la raíz).
* **Uso principal:** Implementar colas de prioridad donde necesitas extraer el elemento mínimo o máximo constantemente en $O(\log N)$.

### C. Graphs (grafos) en Python
* **Qué son:** Conjunto de **Vértices (Nodos)** conectados por **Aristas (Edges)**. Sirven para modelar redes complejas (redes sociales, mapas de navegación, rutas de internet).
* **Tipos:** Dirigidos (con sentido de flujo) o No dirigidos; Ponderados (con costos en las aristas) o No ponderados.
* **Representación:** 
  * Matriz de Adyacencia ($O(V^2)$ espacio).
  * Lista de Adyacencia ($O(V + E)$ espacio, la más utilizada).

---

## Cuándo usar cada estructura de datos en Python

| Problema / Necesidad | Estructura Ideal |
| :--- | :--- |
| Buscar elementos rápidamente por clave o ID | **Hash Table / Diccionario** |
| Mantener un historial de "deshacer" (Undo) o procesamiento secuencial inverso | **Stack (Pila)** |
| Procesar tareas en orden de llegada (Atención al cliente, BFS) | **Queue (Cola)** |
| Búsquedas rápidas en datos ordenados o rangos | **Binary Search Tree (BST)** |
| Obtener siempre el elemento más pequeño o más grande eficientemente | **Min/Max Heap** |
| Modelar relaciones de red, conexiones o rutas | **Grafo** |

## Representación visual de estructuras de datos en Python

Las estructuras son como distintas formas de organizar objetos: en una fila,
en una jerarquía o en una red de conexiones.

```text
Array:          [A] [B] [C]        acceso por índice
Lista enlazada: [A] -> [B] -> [C] -> None
Árbol:                 A            jerarquía
                      / \
                     B   C
Grafo:           A --- B            conexiones
                  \   /
                    C
```

En Python, las listas almacenan referencias a objetos; los nodos enlazados
pueden estar en distintas posiciones de memoria.

## Trampas y casos borde de estructuras de datos en Python

- **Elegir solo por familiaridad:** identifica primero si necesitas acceso
  por índice, búsqueda por clave, orden o prioridad.
- **Suponer que todos los accesos son O(1):** en una lista enlazada hay que
  recorrer nodos; consulta la complejidad de cada operación.
- **Confundir el orden de pila y cola:** prueba varias inserciones y extracciones;
  una pila es LIFO y una cola es FIFO.
- **Ignorar estructuras vacías:** define si una operación devuelve un resultado
  especial o lanza una excepción y prueba ese comportamiento.

## Aplicaciones de estructuras de datos en Python y sistemas

- Usar diccionarios para asociar identificadores de usuarios con sus datos.
- Gestionar solicitudes pendientes mediante colas de trabajo.
- Modelar dependencias entre servicios con grafos.

## Preguntas de entrevista sobre estructuras de datos en Python

- **¿Lista o diccionario para buscar por clave?** Un diccionario suele ofrecer
  O(1) esperado por clave; una búsqueda por valor en una lista cuesta O(n).
- **¿En qué se distinguen pila y cola?** La pila extrae el último elemento
  insertado; la cola extrae el primero.
- **¿Qué estructura modela conexiones entre elementos?** Un grafo representa
  vértices y aristas, por ejemplo, estaciones y rutas.
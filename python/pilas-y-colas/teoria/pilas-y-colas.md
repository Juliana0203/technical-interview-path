# Pilas y colas (Stacks y Queues) en Python

**Idea central:** Una pila extrae el último elemento insertado y una cola el
primero; sirven para gestionar tareas y recorridos. En Python, los extremos de
una lista como pila cuestan O(1) amortizado y los de `deque`, O(1).

Las **Pilas** y **Colas** son estructuras de datos lineales fundamentales que imponen restricciones específicas sobre cómo se pueden insertar y extraer los elementos. A diferencia de los arrays o listas genéricas, no puedes acceder a cualquier elemento de forma arbitraria; solo puedes interactuar con los extremos de la estructura.

---

## 1. Stacks (pilas y LIFO) en Python

Una **Pila** sigue el principio **LIFO** (*Last In, First Out* — El último en entrar es el primero en salir). Piensa en una pila de platos en una cafetería: solo puedes poner un plato nuevo arriba de todo, y solo puedes retirar el plato que está hasta arriba.

### Métodos y complejidad temporal de pilas en Python

| Método | Descripción | Complejidad Temporal |
| :--- | :--- | :--- |
| `push(item)` | Agrega un elemento a la parte superior de la pila. | $O(1)$ amortizado; $O(N)$ si la lista crece |
| `pop()` | Elimina y retorna el elemento de la parte superior. | $O(1)$ amortizado; $O(N)$ si la lista reduce capacidad |
| `peek()` / `top()` | Consulta el valor superior sin eliminarlo. | $O(1)$ |
| `is_empty()` | Verifica si la pila no contiene elementos. | $O(1)$ |
| `size()` | Retorna el número total de elementos en la pila. | $O(1)$ |

### Operaciones de pilas en Python
- **`push(item)`:** Coloca el elemento en la cima de la pila. Si se implementa usando un array dinámico o una lista enlazada por el frente, su costo es constante $O(1)$.
- **`pop()`:** Remueve el elemento que está arriba de todo y lo devuelve. Es crucial para algoritmos de retroceso (*backtracking*), evaluación de expresiones matemáticas y el manejo de la pila de llamadas (*call stack* en recursión).
- **`peek()`:** Permite "espiar" el valor actual que se encuentra en la cima sin alterar la estructura.

---

## 2. Queues (colas y FIFO) en Python

Una **Cola** sigue el principio **FIFO** (*First In, First Out* — El primero en entrar es el primero en salir). Piensa en una fila de personas esperando en la taquilla del cine: la primera persona que llega es la primera en ser atendida y salir.

### Métodos y complejidad temporal de colas en Python

| Método | Descripción | Complejidad Temporal |
| :--- | :--- | :--- |
| `enqueue(item)` / `push()` | Agrega un elemento al final (detrás) de la cola. | $O(1)$ |
| `dequeue()` / `pop()` | Elimina y retorna el elemento del inicio (frente) de la cola. | $O(1)$ *(usando estructuras optimizadas)* |
| `front()` / `peek()` | Consulta el valor del primer elemento sin eliminarlo. | $O(1)$ |
| `is_empty()` | Verifica si la cola no contiene elementos. | $O(1)$ |
| `size()` | Retorna el número total de elementos en la cola. | $O(1)$ |

### Operaciones de colas en Python
- **`enqueue(item)`:** Añade un nuevo elemento en la parte posterior de la cola.
- **`dequeue()`:** Remueve el elemento que está al frente. *Advertencia en Python:* Si usas una lista normal y haces `pop(0)`, desplazas todos los elementos restantes, lo que cuesta $O(N)$. Por ello, para implementar colas eficientes siempre se debe usar `collections.deque`, que permite extracciones al frente en $O(1)$.
- **Aplicaciones principales:** Se utilizan en sistemas de procesamiento de tareas asíncronas, impresoras en red, y en algoritmos de grafos como **BFS (Breadth-First Search)**.

---

## Implementación de pilas y colas en Python

* **Pila (Stack):** Se puede usar directamente una lista normal de Python utilizando `append()` para hacer `push` y `pop()` para extraer el último elemento.
* **Cola (Queue):** Se debe importar `deque` desde el módulo `collections`, usando `append()` para entrar y `popleft()` para salir eficientemente.

La lista guarda referencias a los elementos; `deque` organiza sus referencias en
bloques. `pop`, `peek`, `dequeue` y `front` lanzan `IndexError` si la estructura
está vacía. Para las demás operaciones de las tablas, el peor caso es $O(1)$;
en `push` o `pop` una redimensión puntual de la lista puede tomar $O(N)$.

## Cuándo usar o evitar pilas y colas en Python

Usa una pila para deshacer acciones o analizar expresiones, y una cola para
procesar tareas en orden de llegada o hacer BFS. Ninguna es adecuada si necesitas
acceso aleatorio frecuente; en ese caso usa una lista con índices.

## Representación visual de pilas y colas en Python

La pila se comporta como platos apilados; la cola, como una fila de personas.
Si `A` entra antes que `B`:

```text
Pila (LIFO):  fondo [A, B] cima -> pop() sale B
Cola (FIFO):  salida <- [A, B] <- entrada -> dequeue() sale A
```

## Trampas y casos borde de pilas y colas en Python

- **Invertir LIFO y FIFO:** prueba al menos dos elementos y verifica cuál sale
  primero: el último en una pila y el primero en una cola.
- **Extraer de una estructura vacía:** comprueba si está vacía o maneja
  `IndexError` según el contrato.
- **Usar `list.pop(0)` repetidamente para una cola:** desplaza los elementos;
  usa `deque.popleft()` para extraer del frente.
- **Confundir consulta con extracción:** `peek` o `front` no deben eliminar
  elementos; verifica el tamaño antes y después.

## Aplicaciones de pilas y colas en Python y sistemas

- Una pila guarda acciones para deshacer cambios en un editor.
- Una cola organiza trabajos enviados a una impresora o a un procesador.
- Una pila gestiona llamadas de funciones y una cola permite recorrer grafos
  por niveles con BFS.

## Preguntas de entrevista sobre pilas y colas en Python

- **¿Qué diferencia hay entre LIFO y FIFO?** LIFO extrae el último elemento
  que entró; FIFO extrae el primero.
- **¿Por qué usar `deque` para una cola?** `popleft()` evita desplazar los
  elementos restantes, a diferencia de `list.pop(0)`.
- **¿Qué pasa al extraer de una estructura vacía?** En las implementaciones
  de esta guía se lanza `IndexError`.
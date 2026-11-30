# Grafos (Graphs) en Python: representación, BFS y DFS

**Idea central:** Un grafo representa elementos y conexiones para explorar
redes con BFS o DFS. En Python, los recorridos cuestan O(V + E) esperados
con listas de adyacencia y hashing eficiente.

## Definición y memoria de grafos en Python

Un grafo conecta vértices mediante aristas, como ciudades unidas por carreteras.
Puede ser dirigido o no dirigido, y sus aristas pueden tener pesos. La
[implementación](../grafos-representacion-dfs-bfs.py) usa un diccionario de
conjuntos de vecinos para un grafo no dirigido y sin pesos. Almacena `O(V + E)`
referencias; una matriz de adyacencia necesita `O(V²)` espacio, incluso con
pocas aristas.

## Operaciones y complejidad de grafos, BFS y DFS en Python

Con `V` vértices y `E` aristas alcanzables en un recorrido, suponiendo operaciones
hash esperadas constantes:

| Operación | Descripción | Promedio | Peor caso | Espacio auxiliar |
|---|---|---:|---:|---:|
| Añadir vértice | Crea una entrada si falta | O(1) amortizado | O(V) con colisiones o redimensionamiento | O(1) amortizado |
| Añadir arista | Registra ambos vecinos | O(1) amortizado | O(V) con colisiones o redimensionamiento | O(1) amortizado |
| Matriz de adyacencia | Crea una celda por pareja de vértices | O(V² + E) | O(V² + E·V) con colisiones | O(V²) |
| BFS | Recorre niveles con cola | O(V + E) | O((V + E)·V) con colisiones patológicas | O(V) |
| DFS | Desciende con pila de iteradores | O(V + E) | O((V + E)·V) con colisiones patológicas | O(V) |

Las cotas de peor caso reflejan que los diccionarios y conjuntos pueden sufrir
colisiones; las habituales de `O(V + E)` suponen hashing eficiente.

## BFS, DFS y casos borde de grafos en Python

1. **Vértices y aristas:** `add_vertex` evita duplicados; `add_edge` crea los
   extremos si no existen y registra la conexión en ambos sentidos. Una
   autoarista aparece una vez en el conjunto.
2. **BFS:** marca el origen, lo encola y procesa primero los vecinos más
   cercanos. En un grafo sin pesos, el nivel corresponde al número mínimo de
   aristas desde el origen.
3. **DFS:** marca el origen y usa una pila de iteradores para explorar un
   vecino hasta el fondo antes de volver atrás.
4. **Matriz:** asigna un índice a cada vértice, inicializa una cuadrícula de
   ceros y escribe un `1` por cada conexión. El orden de filas y columnas se
   devuelve junto con la matriz.
5. **Ciclos y desconexión:** el conjunto de visitados evita bucles infinitos;
   solo se recorren los vértices alcanzables. Un origen ausente lanza `KeyError`.
   El orden entre vecinos no está garantizado porque se usan conjuntos.

```text
A -- B -- C    D
BFS desde A visita A, B y C; D está desconectado.
```

## Cuándo usar grafos, BFS o DFS en Python

Usa listas de adyacencia en redes dispersas y BFS para distancias sin pesos.
DFS es útil para explorar componentes. Si la red es muy densa y se consultan
aristas entre pares constantemente, una matriz puede ser conveniente. BFS no
resuelve directamente caminos mínimos con pesos arbitrarios.

## Representación visual de BFS y DFS en grafos de Python

Como al recorrer estaciones conectadas, BFS explora por cercanía y DFS sigue
un camino antes de regresar. Con vecinos procesados en orden alfabético:

```text
      A
     / \
    B   C
    |
    D

BFS desde A: A -> B -> C -> D   (por niveles)
DFS desde A: A -> B -> D -> C   (profundiza primero)
```

Es un orden posible: en el módulo local los vecinos se guardan en conjuntos y
su orden de recorrido no está garantizado.

## Trampas y casos borde de grafos en Python

- **Olvidar los visitados:** un ciclo puede repetir nodos indefinidamente;
  marca cada vértice al descubrirlo.
- **Suponer que todos son alcanzables:** un recorrido desde un origen no visita
  componentes desconectados; inicia otro recorrido en cada vértice pendiente.
- **Usar `list.pop(0)` en BFS:** desplaza elementos y cuesta O(n); utiliza
  `collections.deque` y `popleft()`.
- **Aplicar BFS común a pesos arbitrarios:** minimiza el número de aristas,
  no necesariamente el peso; elige un algoritmo adecuado a los pesos.

## Aplicaciones de grafos en Python y sistemas

- Modelar rutas entre estaciones y buscar trayectos con menos conexiones.
- Detectar dependencias entre paquetes o servicios.
- Explorar relaciones entre usuarios o componentes de una red.

## Preguntas de entrevista sobre grafos en Python

- **¿En qué se diferencian BFS y DFS?** BFS explora por niveles con una cola;
  DFS profundiza antes de volver atrás, usando una pila o recursión.
- **¿BFS encuentra el camino más corto?** Sí, en número de aristas de un
  grafo sin pesos; no necesariamente con pesos arbitrarios.
- **¿Por qué registrar vértices visitados?** Para evitar repetir trabajo o
  recorrer ciclos indefinidamente.

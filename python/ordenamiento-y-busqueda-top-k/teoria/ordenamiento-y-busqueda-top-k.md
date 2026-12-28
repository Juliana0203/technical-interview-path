# Quickselect y Top-K en Python: k-ésimo elemento y montículos

**Idea central:** Quickselect encuentra un elemento por su posición ordenada sin
ordenar toda la lista; con pivotes aleatorios tarda O(n) esperado y O(n²) en el
peor caso. Un montículo (*heap*) de tamaño k mantiene los k mejores candidatos
en O(n log(k + 1)) tiempo y O(k) espacio.

## Definición y funcionamiento interno

Imagina elegir la tercera carta más alta de una baraja. No necesitas ordenar
todas las cartas: puedes separar las menores y mayores alrededor de una carta
pivote, y continuar solo en el grupo que contiene la posición buscada.

**Quickselect** aplica esa partición repetidamente. Esta implementación usa
partición en tres vías para agrupar valores menores, iguales y mayores; crea
una copia de la entrada, por lo que no la modifica. Un **min-heap** es una
lista que representa un árbol binario: cada padre es menor o igual que sus
hijos y el mínimo está en el índice 0. Para los k valores mayores, ese mínimo
es el candidato que se reemplaza cuando aparece un valor mayor.

`n` es el tamaño de entrada, `k` el número de elementos seleccionados y `u`
el número de valores distintos. El espacio auxiliar excluye la entrada y la
salida; en Quickselect se incluye la copia necesaria para no mutar la entrada.

## Tabla de complejidad: selección y Top-K

| Operación | Descripción | Tiempo promedio / esperado | Peor tiempo | Espacio auxiliar |
|---|---|---:|---:|---:|
| `kth_smallest` / `kth_largest` | Quickselect con pivote aleatorio | O(n) esperado | O(n²) | O(n) |
| `top_k_largest` | Min-heap de k elementos, salida descendente | O(n log(k + 1)) | O(n log(k + 1)) | O(k) |
| Insertar en heap de tamaño k | `heappush` / `heapreplace` | O(log(k + 1)) | O(log(k + 1)) | O(1) adicional |
| Consultar mínimo del heap | Acceder a `heap[0]` | O(1) | O(1) | O(1) |
| Ordenar toda la entrada | Alternativa general | O(n log n) | O(n log n) | Depende de la implementación |

Las cotas de heap de la tabla suponen `1 <= k <= n`. Para `k = 0`, la función
Top-K retorna `[]` en O(1). El resultado de `top_k_largest` se ordena al
final, con O(k log(k + 1)), incluido en la cota. Las comparaciones y
operaciones aritméticas se consideran de tamaño acotado.

## Quickselect: pasos y casos borde

1. Verifica que `1 <= k <= n`; la entrada vacía no tiene k-ésimo elemento.
2. Convierte el rango a índice base cero: `k - 1` para el k-ésimo menor y
   `n - k` para el k-ésimo mayor. Los duplicados cuentan como elementos.
3. Escoge un pivote al azar dentro del intervalo activo `[inicio, fin)`.
4. Distribuye los elementos en tres regiones: menores, iguales y mayores.
5. Si el índice buscado cae en la región igual, devuelve el pivote; si no,
   continúa únicamente con la región que contiene ese índice.

La selección iterativa no necesita pila de recursión. Los pivotes aleatorios
dan O(n) **esperado para cualquier entrada fija**, pero elecciones
desafortunadas pueden llevar a O(n²). Agrupar duplicados evita volver a
procesar el grupo igual.

## Top-K con heap: pasos y casos borde

1. Verifica que `0 <= k <= n`. Si `k = 0`, devuelve una lista vacía.
2. Inserta los primeros k elementos en un min-heap.
3. Para cada valor restante, compara con el mínimo: si es mayor, reemplaza el
   mínimo; de lo contrario, descártalo.
4. Ordena el heap de mayor a menor para obtener la salida definida por esta
   función. Duplicados se conservan; `k = n` devuelve todos los elementos.

En un flujo (*stream*), un heap permite procesar datos nuevos sin guardar todo
el historial. Si solo se requiere el conjunto de candidatos, ordenar el heap
final es opcional; la lista interna del heap **no está totalmente ordenada**.

### Frecuencias y puntos cercanos

Para los valores más frecuentes, primero cuenta apariciones. Como ninguna
frecuencia supera n, puedes agrupar valores en n + 1 cubetas y recorrerlas
desde la frecuencia mayor: O(n) esperado con diccionario y O(n) espacio. Los
empates pueden devolverse en cualquier orden si el contrato lo permite.

Para los puntos más cercanos al origen compara `x*x + y*y`, sin calcular
raíces cuadradas: el orden de distancias no cambia. Un max-heap de k distancias
permite descartar el punto más lejano de los candidatos; con `heapq` se simula
con distancias negativas. En empate, distintas selecciones son válidas.

## Representación visual

```text
Quickselect: tercer menor, k = 3, índice 2
[7, 2, 5, 2, 9]   pivote 5
 [2, 2] | [5] | [7, 9]
 índices 0..1  2     3..4  -> respuesta 5

Top 3 mayores:  [4, 1, 7, 5]
heap tras 4,1,7: [1, 4, 7]  (raíz = menor candidato)
llega 5:         [4, 5, 7]  -> salida descendente [7, 5, 4]
```

## Cuándo usar y cuándo evitar estas técnicas

- Usa Quickselect para una consulta de rango sobre datos disponibles cuando
  sea aceptable el tiempo esperado y no necesites ordenar toda la salida.
- Usa heap de tamaño k para un flujo o cuando k sea pequeño frente a n.
- Usa ordenación completa cuando se requieran todos los elementos ordenados o
  muchas consultas de distintos rangos sobre los mismos datos.
- No atribuyas a Quickselect aleatorizado un peor caso O(n); una selección
  determinista con esa garantía requiere otra estrategia.

## Trampas y casos borde

- **Confundir índice y rango:** convierte `k` de base uno a índice de base
  cero antes de particionar.
- **Ignorar duplicados:** el k-ésimo elemento no significa k-ésimo distinto.
- **Elegir un pivote fuera del intervalo activo:** usa `[inicio, fin)` para
  seleccionar y actualizar los límites.
- **Suponer que un heap está ordenado:** solo la raíz es el mínimo garantizado.
- **Valores de k inválidos:** lanza `ValueError` antes de modificar o consultar;
  Top-K permite cero, pero un k-ésimo elemento no.

## Aplicaciones en ingeniería de software

- Mostrar los k eventos más importantes de una secuencia de métricas.
- Identificar elementos cercanos o resultados mejor puntuados en una búsqueda.
- Calcular percentiles aproximados a partir de posiciones de una muestra.

## Preguntas de entrevista

- **¿En qué se diferencia Quickselect de Quick Sort?** Tras particionar,
  Quickselect sigue solo el grupo que contiene la posición objetivo.
- **¿Por qué un min-heap para los k mayores?** La raíz es el menor candidato
  actual y permite decidir rápidamente si se debe reemplazar.
- **¿Quickselect siempre tarda O(n)?** No; O(n) es esperado y O(n²) es el
  peor caso para la versión aleatorizada.

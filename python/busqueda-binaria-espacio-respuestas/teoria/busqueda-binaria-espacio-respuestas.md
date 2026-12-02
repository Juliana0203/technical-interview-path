# Búsqueda binaria en el espacio de respuestas y `bisect` en Python

**Idea central:** La búsqueda binaria sobre respuestas encuentra el menor o
mayor valor que satisface una condición monótona, y `bisect` ubica límites en
listas ordenadas. El costo típico es O(n log R) si cada validación recorre n
elementos y el rango de respuestas tiene tamaño R.

## Definición de binary search on answer y `bisect` en Python

La **búsqueda binaria en el espacio de respuestas** no busca un elemento dentro
de una lista: busca una respuesta numérica posible. Se diseña una función
`feasible(x)` que indica si `x` satisface el problema. Si al aumentar `x` la
condición pasa de falsa a verdadera, se puede localizar el primer valor válido
descartando mitades.

Es como ajustar la capacidad de un recipiente: si una capacidad funciona,
cualquier capacidad mayor también funciona. La frontera entre lo que no alcanza
y lo que sí alcanza es la respuesta mínima.

`bisect`, de la biblioteca estándar de Python, aplica búsqueda binaria a una
secuencia ya ordenada para encontrar posiciones de inserción. `bisect_left`
encuentra el primer índice cuyo valor es mayor o igual al objetivo;
`bisect_right` encuentra el primero estrictamente mayor. No insertan valores ni
ordenan la lista.

## Operaciones y complejidad de búsqueda binaria en Python

Con `n` elementos, rango numérico de tamaño `R = high - low + 1`, y una
verificación que cuesta O(n):

| Operación | Uso | Tiempo | Espacio auxiliar |
|---|---|---:|---:|
| `lower_bound` | Primer índice con valor `>= target` | O(log n) | O(1) |
| `upper_bound` | Primer índice con valor `> target` | O(log n) | O(1) |
| `bisect_left` / `bisect_right` | Límites de inserción en secuencia ordenada | O(log n) | O(1) |
| `first_true` | Primer entero factible en un rango | O(log R) evaluaciones | O(1), sin contar la función |
| Koko, capacidad de envío o ramos | Busca una respuesta con verificación lineal | O(n log R) | O(1) |

`bisect` presupone que los datos ya están ordenados. Insertar en una lista con
`insort` puede costar O(n), porque desplaza elementos, aunque localizar la
posición tome O(log n). En los problemas de búsqueda de respuesta, `R` es la
cantidad de valores candidatos: por ejemplo, `max(piles)` para la velocidad de
comer o `sum(weights) - max(weights) + 1` para la capacidad de envío.

## Cómo aplicar binary search on answer en Python

### 1. Definir el predicado monótono `feasible`

El predicado debe responder la misma pregunta que el problema para una
respuesta candidata. Para una respuesta mínima suele tener esta forma:

```text
candidato:    pequeño ---------------------- grande
feasible:       False False False True True True
                               ^
                     primer candidato válido
```

Antes de buscar, identifica la dirección de la monotonicidad y construye
límites que incluyan la respuesta. Si buscas el mínimo válido, el extremo alto
debe ser factible; si no lo es, no existe respuesta dentro del rango.

### 2. Usar `first_true`

`first_true(low, high, feasible)` busca el primer entero válido en un intervalo
inclusivo. Si `feasible(high)` es falso, devuelve `None`. En otro caso, mantiene
la frontera: si el medio es factible, conserva la mitad izquierda; si no lo es,
busca a la derecha.

El intervalo se reduce a la mitad en cada iteración, por lo que la cantidad de
evaluaciones es O(log R). Si el predicado cuesta O(n), el costo total es
O(n log R).

### 3. Hallar una posición de inserción con `bisect`

```python
from bisect import bisect_left, bisect_right

values = [1, 2, 2, 2, 5]
first_two = bisect_left(values, 2)   # 1
after_twos = bisect_right(values, 2) # 4
count_twos = after_twos - first_two # 3
```

Las búsquedas devuelven posiciones en base cero. Para listas vacías ambas
devuelven `0`; para duplicados, izquierda y derecha delimitan el grupo igual
al objetivo.

### 4. Aplicaciones de búsqueda de respuesta

- **Velocidad mínima:** para cada velocidad se suman las horas necesarias; si
  cabe dentro del plazo, velocidades mayores también son válidas.
- **Capacidad mínima de envío:** se simula el empaquetado en orden; aumentar la
  capacidad no puede aumentar los días requeridos.
- **Días para ramos:** se cuenta cuántos ramos consecutivos se pueden formar
  para un día candidato; al esperar más días, ninguna flor vuelve a dejar de
  estar disponible.

## Cuándo usar o evitar `bisect` y búsqueda de respuesta en Python

Usa `bisect` para buscar límites o contar duplicados en una lista ordenada.
Usa búsqueda binaria sobre respuestas cuando el rango candidato es ordenable y
puedes comprobar factibilidad de manera monótona. No apliques búsqueda binaria
si la lista no está ordenada o si el predicado alterna entre verdadero y falso.
Si el rango de respuestas es pequeño, una búsqueda lineal puede ser más simple;
si los datos cambian entre consultas, considera mantener el orden con otra
estructura.

## Representación visual de `bisect` y búsqueda de respuesta en Python

La frontera funciona como una puerta: cada prueba indica si la respuesta
candidata es demasiado pequeña o ya sirve.

```text
Velocidad candidata:  1   2   3   4   5   6
Horas necesarias:     8   5   4   3   3   2
Límite de horas:              4
¿Factible?:           no  no  sí  sí  sí  sí
                            ^
                 primera velocidad factible = 3

bisect_left([1, 2, 2, 5], 2)  -> índice 1
bisect_right([1, 2, 2, 5], 2) -> índice 3
```

## Trampas y casos borde de búsqueda binaria en Python

- **Predicado no monótono:** antes de buscar, demuestra que después de la
  frontera la factibilidad no vuelve a cambiar.
- **Límites incorrectos:** incluye una solución posible y comprueba la
  factibilidad del extremo alto antes de iniciar la búsqueda.
- **Error de uno en intervalos:** `first_true` usa límites inclusivos, mientras
  `bisect` devuelve una posición de inserción y su extremo derecho no se incluye.
- **Redondeo incorrecto:** para horas por pila usa división techo entera,
  `(pila + velocidad - 1) // velocidad`, no división flotante.
- **Olvidar restricciones especiales:** en ramos, exige `m * k <= n`; en
  listas vacías o plazos imposibles define un resultado o error explícito.

## Aplicaciones de binary search en Python y sistemas

- Ajustar velocidad, capacidad o presupuesto mínimo para cumplir un plazo.
- Localizar límites de rangos de fechas, puntuaciones o precios ordenados.
- Encontrar el primer umbral que satisface una condición de rendimiento.

## Preguntas de entrevista sobre búsqueda binaria en Python

- **¿Qué se busca en binary search on answer?** Un valor candidato mínimo o
  máximo cuya función de factibilidad sea monótona.
- **¿Qué diferencia hay entre `bisect_left` y `bisect_right`?** La izquierda
  se ubica antes de los valores iguales y la derecha después.
- **¿Por qué puede ser O(n log R)?** La búsqueda realiza O(log R) pruebas y
  cada prueba puede recorrer los n elementos.

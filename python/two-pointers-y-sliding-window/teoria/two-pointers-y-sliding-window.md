# Dos punteros y ventana deslizante (Two Pointers y Sliding Window) en Python

**Idea central:** Dos punteros recorren una secuencia y una ventana mantiene
un segmento contiguo para evitar trabajo repetido. En los casos de esta guía,
las operaciones son O(n) bajo los supuestos indicados para datos y hashing.

- **Fecha de generación:** 2026-11-30
- **Lenguaje principal:** Python
- **Estado:** Tema completado

## Definición de dos punteros y ventana deslizante en Python

**Two Pointers** utiliza dos posiciones para recorrer una secuencia y descartar opciones sin volver a examinarlas todas. Según el problema, los punteros pueden avanzar desde extremos opuestos o en la misma dirección a distintas velocidades. Por ejemplo, en una lista ordenada podemos buscar dos números cuya suma sea un objetivo acercando los extremos.

**Sliding Window** o ventana deslizante mantiene un intervalo contiguo delimitado por dos índices. Al avanzar, incorpora elementos por un extremo y retira elementos por el otro, actualizando un estado como la suma o las frecuencias. Puede tener tamaño fijo o variable.

En Python, los índices son enteros que se refieren a posiciones de la lista o cadena original: no se copian sus elementos. Una lista almacena referencias a objetos, no necesariamente los valores numéricos contiguos. El estado adicional puede ser constante (por ejemplo, una suma) o crecer con la cantidad de caracteres distintos (un diccionario). Evitar cortes como `nums[left:right]` en cada paso: cada corte crea una lista nueva y cuesta tiempo y memoria proporcionales a su longitud.

### Cómo imaginar dos punteros y ventanas deslizantes en Python

- **Extremos opuestos:** dos personas revisan una fila desde los extremos y se acercan cuando pueden descartar un extremo.
- **Ventana:** un marco se desliza sobre una fila; se actualiza lo que entra y sale en vez de contar de nuevo todo lo que contiene.

## Operaciones y complejidad de dos punteros y ventanas en Python

Sean `n` la longitud de la entrada, `k` el ancho de una ventana fija y `d` el número de caracteres distintos encontrados. La tabla describe las implementaciones del módulo del tema, bajo el modelo usual de operaciones sobre números de tamaño acotado y diccionario con hashing eficiente. Los costes espaciales son auxiliares, excluida la entrada.

| Operación | Descripción | Tiempo promedio | Peor caso | Espacio auxiliar |
|---|---|---:|---:|---:|
| Invertir una lista | Intercambia extremos y los acerca | `O(n)` | `O(n)` | `O(1)` |
| Buscar una pareja en lista ordenada | Valida el orden y acerca extremos según la suma | `O(n)` | `O(n)` | `O(1)` |
| Suma máxima de ventana fija | Añade el elemento nuevo y resta el que sale | `O(n)` | `O(n)` | `O(1)` |
| Ventana mínima con suma objetivo | Expande y contrae una ventana de números positivos | `O(n)` | `O(n)` | `O(1)` |
| Subcadena más larga sin repetición | Avanza el límite izquierdo según la última aparición | `O(n)` | `O(n²)` con colisiones patológicas del diccionario | `O(d)` |

En la búsqueda de pareja, la validación del orden implica recorrer la lista incluso si el par está en los extremos. Para la ventana variable, aunque haya un `while` dentro de un `for`, cada puntero avanza como máximo `n` veces en total: por eso el recorrido es lineal. La longitud `k` debe cumplir `1 <= k <= n`. Las cotas de diccionario son las esperadas en Python; las colisiones pueden degradarlas.

## Dos punteros y ventanas deslizantes paso a paso en Python

### 1. Invertir una lista con dos punteros en Python

1. Sitúa `left` en `0` y `right` en `n - 1`.
2. Mientras `left < right`, intercambia los elementos de ambos índices.
3. Avanza `left` y retrocede `right`.
4. Si queda un elemento central, ya está en su posición.

Para una lista vacía o de un elemento no hay intercambios. Se modifica la lista original, por lo que cualquier otra referencia a ella observará el cambio.

### 2. Buscar una pareja con dos punteros en Python

Para `nums = [1, 2, 4, 7]` y `target = 6`:

1. Compara los extremos: `1 + 7 = 8`. Como la lista está ordenada, combinar `7` con cualquier elemento entre los extremos tampoco puede dar menos de `8`; descarta `7`.
2. Compara `1 + 4 = 5`. Combinar `1` con cualquier elemento restante no supera `5`; descarta `1`.
3. `2 + 4 = 6`: devuelve los índices `(1, 2)` en base cero.

Si los punteros se encuentran sin hallar un par, devuelve `None`; no se reutiliza el mismo índice. La implementación valida que la lista esté en orden no decreciente y lanza `ValueError` si no lo está. Funciona con duplicados y negativos siempre que la lista esté ordenada.

### 3. Suma máxima con ventana deslizante fija en Python

Calcula la suma de los primeros `k` elementos. Después, para cada posición `right` desde `k`, incorpora `nums[right]` y retira `nums[right - k]`. Así se mantiene la suma de exactamente `k` elementos.

```text
nums = [2, -1, 3, 4], k = 2
[2, -1] -> 1
[-1, 3] -> 2
[3, 4]  -> 7  (máximo)
```

Inicializa el máximo con la primera ventana, no con cero: todas las sumas pueden ser negativas. `k <= 0`, `k > n` y una lista vacía no tienen una ventana válida y generan `ValueError`.

### 4. Ventana deslizante mínima con suma objetivo en Python

Este método requiere **valores estrictamente positivos** y un objetivo positivo:

1. Expande la ventana agregando el elemento de la derecha.
2. Mientras la suma sea al menos el objetivo, registra su longitud y retira el elemento izquierdo.
3. Continúa hasta recorrer toda la lista; si no existe ventana válida, devuelve `0`.

La positividad garantiza que agregar elementos no disminuye la suma y retirar elementos no la aumenta. Con negativos, contraer de esta forma puede perder la respuesta: para objetivo `3` y `[1, -1, 3]`, el algoritmo podría pasar por alto la ventana `[3]`. La implementación rechaza objetivos o elementos no positivos con `ValueError`; para una lista vacía y objetivo válido devuelve `0`. Si se admiten negativos, se necesitan otras técnicas, como sumas acumuladas y una cola monótona, según el problema.

### 5. Subcadena sin caracteres repetidos con ventana en Python

Mantén la última posición vista de cada carácter y un índice izquierdo:

1. Al visitar el carácter en `right`, comprueba si apareció dentro de la ventana.
2. Si ocurrió, mueve `left` a una posición después de esa aparición. Usa `max(left, ultima + 1)` para no retroceder.
3. Actualiza la última posición y el máximo `right - left + 1`.

El diccionario conserva hasta `d` caracteres distintos de toda la entrada, no solo los de la ventana actual. Una cadena vacía produce `0`; los caracteres se comparan tal como aparecen, con distinción entre mayúsculas y minúsculas.

## Cuándo usar o evitar dos punteros y ventanas en Python

| Situación | Elección | Motivo |
|---|---|---|
| Buscar una pareja en una lista ordenada | Dos extremos | Cada comparación permite descartar un extremo. |
| Encontrar suma máxima de `k` elementos contiguos | Ventana fija | Evita volver a sumar cada segmento completo. |
| Buscar el segmento contiguo mínimo que alcanza un objetivo con valores positivos | Ventana variable | La suma cambia de forma monótona al expandir o contraer. |
| Consultar repetidamente sumas de rangos arbitrarios | Sumas acumuladas | Tras un preprocesamiento lineal, cada consulta puede ser `O(1)`. |
| Buscar pareja sin ordenar y conservar índices originales | Tabla hash | Ordenar puede alterar los índices; hashing suele resolverlo en `O(n)` esperado. |
| Subarreglos con negativos y objetivo de suma | Evaluar otro algoritmo | La regla de contracción para números positivos ya no es válida. |
| Elementos no contiguos | Otro patrón | Una ventana representa un intervalo contiguo, no una subsecuencia arbitraria. |

## Errores frecuentes de dos punteros y ventanas en Python

1. Aplicar dos extremos para suma de parejas sin garantizar que la entrada esté ordenada.
2. Confundir índices de base cero del módulo con los de base uno que exige LeetCode 167.
3. Olvidar retirar el elemento que sale de una ventana fija.
4. Inicializar el máximo de una ventana en cero cuando existen números negativos.
5. Contraer una ventana de suma con negativos sin demostrar que el invariante sigue siendo válido.
6. Retroceder `left` en la búsqueda de caracteres repetidos y volver a incluir duplicados.
7. Recalcular un segmento o crear un corte completo en cada iteración, perdiendo la eficiencia lineal.

## Ejercicios de dos punteros y ventanas deslizantes en Python

- [344. Reverse String](../ejercicios/reverse-string_leetcode.py): extremos opuestos.
- [167. Two Sum II - Input Array Is Sorted](../ejercicios/two-sum-ii_leetcode.py): pareja en lista ordenada.
- [3. Longest Substring Without Repeating Characters](../ejercicios/longest-substring-without-repeating-characters_leetcode.py): ventana variable con posiciones.
- [209. Minimum Size Subarray Sum](../ejercicios/minimum-size-subarray-sum_leetcode.py): ventana variable con suma positiva.

## Representación visual de dos punteros y ventanas en Python

Dos personas se acercan desde los extremos; una ventana, en cambio, es un
marco que se desliza sobre posiciones contiguas.

```text
Dos extremos para sumar 6:
[1, 2, 4, 7]  -> 1 + 7 = 8: mover derecha
 ^        ^
[1, 2, 4, 7]  -> 1 + 4 = 5: mover izquierda
 ^     ^
[1, 2, 4, 7]  -> 2 + 4 = 6: encontrado
    ^  ^

Ventana fija de tamaño 2:
[[2, -1], 3, 4] -> [2, [-1, 3], 4] -> [2, -1, [3, 4]]
```

Los corchetes interiores solo indican el intervalo activo; no implican copiar
la lista mediante cortes.

## Trampas y casos borde de dos punteros y ventanas en Python

Para evitar los errores enumerados arriba:

- **Orden e índices:** verifica que la entrada de dos extremos esté ordenada y
  adapta los índices de base cero o uno al contrato del problema.
- **Ventana fija y negativos:** valida `1 <= k <= n`, resta el valor que sale
  e inicializa el máximo con la primera ventana, no con cero.
- **Ventana variable:** para contraer según una suma, verifica la positividad
  requerida; con negativos utiliza otra estrategia adecuada.
- **Repeticiones y eficiencia:** evita retroceder `left` con `max` y actualiza
  el estado incrementalmente en lugar de copiar o recalcular cada ventana.

## Aplicaciones de dos punteros y ventanas en Python y sistemas

- Calcular métricas sobre las últimas `k` muestras de un sensor.
- Buscar segmentos contiguos de registros que cumplen una condición.
- Comparar secuencias ordenadas o buscar parejas que satisfacen un objetivo.

## Preguntas de entrevista sobre dos punteros y ventanas en Python

- **¿En qué se diferencian ambos patrones?** Dos punteros marcan posiciones
  que avanzan según el problema; una ventana representa un intervalo contiguo.
- **¿Una ventana de suma mínima admite números negativos?** La estrategia
  local requiere valores positivos; con negativos puede perder la respuesta.
- **¿Por qué la ventana variable puede ser O(n)?** Aunque haya un `while`
  interno, cada extremo avanza como máximo `n` veces en total.

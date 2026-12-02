# Sumas prefijas y arreglos de diferencia (Prefix Sum) en Python

**Idea central:** Las sumas prefijas convierten consultas de suma de rangos en
restas rápidas; los arreglos de diferencia hacen eficiente aplicar muchas
actualizaciones sobre rangos. En Python, construir prefijos cuesta O(n), cada
consulta cuesta O(1), y aplicar `u` actualizaciones cuesta O(n + u).

## Definición y funcionamiento de Prefix Sum en Python

Una **suma prefija** guarda los totales acumulados de una secuencia. Es como
leer el medidor de una fila de habitaciones: restar la lectura al salir de la
primera habitación de la lectura al salir de la última da el consumo del tramo.
La implementación de este tema agrega un cero inicial para que la fórmula
funcione también cuando el rango comienza en el índice cero.

Para una lista `nums`, se define `prefix[0] = 0` y
`prefix[i + 1] = prefix[i] + nums[i]`. Así, la suma inclusiva entre `left` y
`right` es `prefix[right + 1] - prefix[left]`.

```text
nums:    [  3,  -2,   5,   4 ]
índice:     0    1    2    3
prefix: [0,  3,   1,   6,  10]

suma nums[1..3] = prefix[4] - prefix[1] = 10 - 3 = 7
```

Los prefijos también sirven para contar subarreglos con una suma objetivo. Si
el prefijo actual es `p`, cada prefijo anterior de valor `p - k` forma un
subarreglo cuya suma es `k`. Un diccionario guarda cuántas veces aparece cada
prefijo; el prefijo cero aparece una vez antes de procesar elementos.

### Arreglos de diferencia (Difference Arrays)

Un arreglo de diferencia almacena los cambios entre posiciones consecutivas.
Para sumar `delta` a cada índice de un rango inclusivo `[left, right]`, se suma
`delta` en `diff[left]` y se resta en `diff[right + 1]`. Al final, una suma
acumulada reconstruye los valores actualizados.

```text
Rango [1, 3] += 5:
diff:       [0,  5,  0,  0, -5]
prefijo:    [0,  5,  5,  5,  0]
```

La posición adicional en `right + 1` permite cerrar una actualización que
termina en el último elemento.

## Operaciones y complejidad de sumas prefijas en Python

Con `n` elementos, `u` actualizaciones, `r × c` celdas y hashing promedio
constante:

| Operación | Descripción | Tiempo | Espacio auxiliar |
|---|---|---:|---:|
| Construir suma prefija 1D | Acumular valores en una pasada | O(n) | O(n) |
| Consultar rango 1D | Restar dos prefijos | O(1) | O(1) |
| Contar subarreglos de suma `k` | Prefijo y frecuencia de prefijos | O(n) esperado | O(n) |
| Aplicar actualizaciones de rango | Marcar extremos y reconstruir | O(n + u) | O(n) |
| Construir suma prefija 2D | Acumular una matriz | O(r · c) | O(r · c) |
| Consultar rectángulo 2D | Combinar cuatro prefijos | O(1) | O(1) |

Las operaciones sobre rangos son inclusivas. La construcción 2D supone una
matriz rectangular. `build_2d_prefix_sum` admite una matriz vacía y devuelve
`[[0]]`; consultar un rango fuera de límites lanza `IndexError`. Los rangos
invertidos lanzan `ValueError`.

## Operaciones de Prefix Sum paso a paso en Python

### 1. Construir y consultar prefijos 1D

1. Comienza con el prefijo cero: no se ha sumado ningún elemento.
2. Para cada valor, agrega el acumulado anterior y el valor actual.
3. Para consultar `[left, right]`, resta `prefix[left]` de `prefix[right + 1]`.

La lista original no se modifica. Los valores negativos y cero se procesan
igual que los positivos.

### 2. Contar subarreglos con suma objetivo

1. Inicia el prefijo actual en cero y registra una vez el prefijo cero.
2. Para cada valor, actualiza el prefijo actual.
3. Añade al resultado cuántas veces se vio `prefijo - objetivo`.
4. Registra el prefijo actual para los elementos siguientes.

Este enfoque admite valores negativos. A diferencia de una ventana deslizante
por suma, no necesita que los elementos sean positivos.

### 3. Actualizar rangos con diferencias

1. Valida la longitud y los extremos inclusivos de cada actualización.
2. Suma el cambio al inicio y réstalo justo después del final.
3. Acumula las diferencias para obtener los valores finales.

La función `apply_range_updates` comienza con todos los valores en cero. Si se
requieren valores iniciales distintos de cero, se inicializa `diff` con sus
diferencias antes de marcar las actualizaciones.

### 4. Consultar rectángulos 2D

Para una matriz de prefijos con una fila y columna adicionales, el rectángulo
`[top..bottom] × [left..right]` se calcula con inclusión-exclusión:

```text
P[bottom + 1][right + 1] - P[top][right + 1]
- P[bottom + 1][left] + P[top][left]
```

Se resta el área superior y la izquierda, y se vuelve a sumar la esquina que
se restó dos veces. El preprocesamiento cuesta O(r · c); cada consulta es O(1).

## Cuándo usar o evitar Prefix Sum en Python

Usa sumas prefijas cuando la secuencia no cambia y hay muchas consultas de
rango. Usa diferencias cuando primero se acumulan actualizaciones sobre muchos
rangos y después se necesita el resultado final. Para actualizaciones y
consultas intercaladas, considera un Fenwick Tree o un Segment Tree. Para una
sola suma de rango, un recorrido directo puede ser más simple y ahorrar la
memoria del prefijo.

## Representación visual de sumas prefijas y diferencias en Python

Como un recibo acumulado, una suma prefija permite restar dos totales y obtener
el subtotal entre ellos. Una diferencia registra dónde empieza y termina un
cambio:

```text
nums:      [2, 4, 1, 3]
prefix:    [0, 2, 6, 7, 10]
consulta [1, 3] -> prefix[4] - prefix[1] = 10 - 2 = 8

diff para sumar +5 en [1, 2]:
           [0, 5, 0, -5, 0]
acumulado: [0, 5, 5,  0, 0]
```

## Trampas y casos borde de Prefix Sum en Python

- **Desfase de índices:** define si el rango es inclusivo; aquí la suma usa
  `prefix[right + 1] - prefix[left]`.
- **Olvidar el prefijo cero:** guarda una posición inicial extra para cubrir
  rangos que comienzan en cero.
- **Usar Sliding Window con negativos:** la suma no es monótona; usa prefijos
  y frecuencias para contar subarreglos con suma objetivo.
- **Cerrar mal una actualización:** resta el cambio en `right + 1` y reserva
  esa posición adicional en el arreglo de diferencia.
- **Aplicar cuatro esquinas con signos incorrectos:** usa inclusión-exclusión
  para consultas rectangulares 2D y prueba rangos de una sola celda.

## Aplicaciones de Prefix Sum en Python y sistemas

- Consultar rápidamente sumas de rangos de ventas, lecturas o métricas.
- Procesar reservas, incrementos o cambios masivos sobre intervalos.
- Responder consultas de suma sobre regiones de una imagen o una cuadrícula.

## Preguntas de entrevista sobre Prefix Sum en Python

- **¿Cómo se calcula la suma inclusiva de `[left, right]`?** Se resta
  `prefix[left]` de `prefix[right + 1]`.
- **¿Se pueden contar subarreglos con números negativos?** Sí; un diccionario
  de frecuencias de prefijos funciona aunque haya valores negativos.
- **¿Cuándo conviene un arreglo de diferencia?** Cuando se acumulan muchas
  actualizaciones de rangos y se reconstruye la secuencia al final.

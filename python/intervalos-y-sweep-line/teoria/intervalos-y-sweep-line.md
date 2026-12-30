# Intervalos y Sweep Line en Python | Interval Problems

**Idea central:** Los intervalos modelan rangos y eventos en el tiempo. Ordenar
por inicio permite fusionarlos o recorrerlos con dos punteros; Sweep Line
ordena eventos y mantiene un estado activo. Los algoritmos típicos cuestan
O(n log n), dominados por la ordenación.

## Definición y funcionamiento interno

Un intervalo es un par `[inicio, fin]` que representa un rango. En esta guía
los intervalos son **cerrados**: ambos extremos pertenecen al rango. Dos
intervalos cerrados se solapan si `siguiente_inicio <= fin_actual`, por lo que
`[1, 3]` y `[3, 5]` se fusionan. Algunos problemas, como Non-overlapping
Intervals, consideran que dos tareas pueden tocarse sin conflicto: allí la
condición de conflicto es estricta, `siguiente_inicio < fin_actual`.

Los pares se guardan como listas de dos enteros; no existe una conexión especial
en memoria. **Sweep Line** ordena puntos de inicio y fin y simula una línea que
avanza; un contador resume cuántos intervalos están activos. Para extremos
iguales el orden de los eventos importa y debe corresponder a la semántica
cerrada o abierta del problema.

## Operaciones y complejidad de intervalos

`n` es el número total de intervalos y `a`, `b` las longitudes de dos listas.
El espacio auxiliar excluye la lista de salida.

| Operación | Descripción | Tiempo promedio | Peor tiempo | Espacio auxiliar |
|---|---|---:|---:|---:|
| Fusionar intervalos | Ordenar por inicio y extender el final | O(n log n) | O(n log n) | O(n) |
| Insertar un intervalo | Recorrer antes, fusionar solapados y copiar después | O(n) con entrada ordenada | O(n) | O(n) de salida |
| Eliminar solapamientos | Greedy por final más temprano | O(n log n) | O(n log n) | O(n) |
| Intersección de listas | Dos punteros sobre intervalos ordenados | O(a + b) | O(a + b) | O(1) auxiliar |
| Sweep Line: concurrencia máxima | Ordenar eventos y mantener activos | O(n log n) | O(n log n) | O(n) |

Si los intervalos ya vienen ordenados, fusionarlos cuesta O(n) en tiempo. Para
intervalos cerrados, la intersección es vacía cuando `max(inicios) >
min(finales)`; si ambos valores coinciden, hay un punto de intersección válido.
Para intervalos semiabiertos `[inicio, fin)`, la regla de igualdad cambia.

## Fusión de intervalos y `insert_interval`

### Fusionar intervalos

1. Valida que cada par tenga dos extremos y que `inicio <= fin`.
2. Ordena una copia por inicio.
3. Si el próximo inicio es menor o igual al final actual, amplía el final con
   el máximo de ambos.
4. Si no se solapan, guarda el intervalo actual y comienza otro.

La entrada vacía produce `[]`. La implementación no modifica la entrada y
también fusiona intervalos repetidos, anidados y que comparten un extremo.

### Insertar en intervalos ordenados

La entrada debe estar ordenada y no tener solapamientos. Se copian primero los
intervalos estrictamente anteriores, se fusionan los que tocan o se solapan con
el nuevo y luego se agregan los posteriores. Se valida la precondición para
evitar resultados incorrectos silenciosos. Si la lista está vacía, devuelve
una copia del intervalo insertado.

## Greedy: mínimo de intervalos a eliminar

Ordena por hora final ascendente. Conserva el intervalo que termina más pronto;
todo intervalo que comience **antes** de ese final se solapa y debe eliminarse.
Si empieza exactamente al final anterior, ambas tareas pueden conservarse en
este problema. Una lista con cero o un intervalo no requiere eliminaciones.

Este greedy minimiza el número de intervalos descartados porque elegir el final
más temprano deja el mayor espacio posible para los intervalos siguientes.
No se debe reutilizar la regla de fusión de intervalos cerrados: la definición
de conflicto de cada ejercicio es distinta.

## Intersección de listas ordenadas

1. Compara el intervalo actual de cada lista.
2. Calcula `inicio = max(inicios)` y `fin = min(finales)`.
3. Si `inicio <= fin`, agrega la intersección cerrada.
4. Avanza la lista cuyo intervalo termina primero; si terminan igual, avanza
   ambos.

La entrada vacía produce `[]`. Las dos listas deben ser internamente ordenadas
y no solapadas; de lo contrario, el avance voraz puede perder intersecciones.

## Sweep Line para contar concurrencia

Para intervalos cerrados se crean los eventos `(inicio, +1)` y `(fin, -1)`.
Al ordenar, los inicios se procesan antes que los finales en una misma
coordenada, ya que ese punto pertenece a ambos intervalos. El contador activo
se actualiza evento por evento y su máximo es el número de intervalos
simultáneos. Un intervalo de longitud cero cuenta como activo en su punto.

## Representación visual

```text
Intervalos cerrados: [1, 3] y [3, 5] -> se fusionan: [1, 5]

Sweep Line en x = 3:
 [1, 3]  termina en 3
    [3, 5] comienza en 3
 Orden de eventos en 3: +1 (inicio), luego -1 (final)
 Activos en el punto 3: ambos intervalos

Lista A: [0, 2] [5, 10]
Lista B: [1, 5] [8, 12]
Cruces:  [1, 2] [5, 5] [8, 10]
```

## Cuándo usar y cuándo evitar intervalos y Sweep Line

Usa fusión cuando necesitas unificar rangos, dos punteros cuando ambas listas
ya están ordenadas y Sweep Line para responder preguntas sobre solapamientos
globales. Para consultas dinámicas de rango con muchas actualizaciones, evalúa
un árbol de segmentos o una estructura ordenada. Si los límites son abiertos,
infinitos o multidimensionales, documenta la semántica antes de aplicar las
comparaciones de este tema.

## Trampas y casos borde

- **Confundir intervalos cerrados y semiabiertos:** decide qué significa tocar
  un extremo y usa `<` o `<=` consistentemente.
- **Ordenar por inicio en todos los problemas:** el greedy de eliminación
  requiere ordenar por final.
- **Eventos empatados sin prioridad:** en intervalos cerrados procesa inicios
  antes de finales para contar coincidencias.
- **Mutar la entrada:** ordena una copia si la función promete conservarla.
- **Asumir entradas válidas y ordenadas:** verifica forma, extremos y las
  precondiciones que necesita cada algoritmo.

## Aplicaciones en ingeniería de software

- Fusionar rangos de disponibilidad, reservas o ventanas de mantenimiento.
- Detectar picos de concurrencia en tareas, conexiones o uso de recursos.
- Combinar rangos de fechas o índices en resultados paginados y analítica.

## Preguntas de entrevista

- **¿Por qué se ordenan intervalos para fusionarlos?** Tras ordenarlos por
  inicio, solo hace falta comparar con el último rango combinado.
- **¿Se fusionan `[1, 3]` y `[3, 5]`?** Sí bajo semántica cerrada; en problemas
  de tareas compatibles al tocarse puede usarse una regla estricta distinta.
- **¿Cuándo elegir Sweep Line?** Cuando la pregunta depende del número de
  intervalos activos a medida que avanza una coordenada.

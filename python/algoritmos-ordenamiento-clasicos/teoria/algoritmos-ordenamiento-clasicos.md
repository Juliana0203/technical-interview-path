# Ordenamiento clásico en Python: Merge Sort, Quick Sort y Counting Sort

**Idea central:** Ordenar organiza datos para facilitar búsquedas y análisis.
Merge Sort garantiza O(n log n), Quick Sort aleatorizado tiene O(n log n)
esperado y Counting Sort cuesta O(n + R) para enteros de un rango R.

## Definición y funcionamiento interno

Imagina organizar cartas: puedes dividir el mazo y juntar mitades ordenadas
(*Merge Sort*), separarlo alrededor de una carta pivote (*Quick Sort*), o contar
cuántas cartas hay de cada valor (*Counting Sort*).

En Python, una lista almacena referencias a objetos; estas implementaciones
devuelven listas nuevas y no modifican la entrada. Merge Sort usa una copia
auxiliar para combinar segmentos. Quick Sort intercambia elementos dentro de
una copia, y Counting Sort reserva contadores para cada entero entre el mínimo
y el máximo. Sean `n` el número de elementos y `R = max - min + 1`.

## Tabla de complejidad: sorting algorithms en Python

El espacio es auxiliar, sin contar la lista devuelta; las cotas temporales
incluyen construir la salida. Los tiempos de Quick Sort son esperados respecto
a sus pivotes aleatorios, para cualquier entrada fija.

| Algoritmo | Operación | Tiempo promedio / esperado | Peor tiempo | Espacio auxiliar | Estable |
|---|---|---:|---:|---:|---|
| Merge Sort | Dividir y combinar | O(n log n) | O(n log n) | O(n) | Sí |
| Quick Sort | Particionar en tres grupos | O(n log n) esperado | O(n²) | O(log n) pila | No |
| Counting Sort | Contar enteros por valor | O(n + R) | O(n + R) | O(R) | No aplica a enteros indistinguibles |

Una ordenación es **estable** si conserva el orden original de elementos con
igual clave. Las funciones trabajan con enteros; para otros objetos habría que
definir una clave y preservar su identidad. Además del espacio de la tabla,
cada función devuelve una lista de O(n). Se consideran comparaciones y
operaciones aritméticas de tamaño acotado.

## Merge Sort: dividir y combinar

1. Divide la lista en mitades hasta llegar a segmentos de tamaño uno.
2. Combina cada par de segmentos ya ordenados usando dos índices.
3. En igualdad toma primero el elemento izquierdo, conservando el orden.
4. Copia el resultado combinado al segmento de la lista de trabajo.

La implementación es iterativa: empieza con bloques de tamaño 1 y duplica su
tamaño tras cada pasada. Una lista vacía o de un solo elemento devuelve una
copia sin cambios. En cada pasada se procesan O(n) elementos y hay O(log n)
pasadas.

## Quick Sort: partición de tres vías

1. Selecciona uniformemente al azar un índice de pivote del segmento activo.
2. Separa el segmento en valores menores, iguales y mayores que el pivote.
3. Los iguales ya están en su posición relativa respecto a ambos grupos.
4. Repite sobre los dos segmentos restantes.

Los límites se gestionan con una pila explícita: se procesa inmediatamente el
segmento más pequeño y se guarda el mayor. Así la pila usa O(log n) entradas,
incluso si los pivotes son malos. Los pivotes desfavorables aún pueden causar
O(n²) tiempo; los duplicados se agrupan en una sola partición. La entrada no
se altera porque se ordena una copia.

## Counting Sort: contar valores enteros

1. Encuentra el mínimo y el máximo para calcular el rango `R`.
2. Crea `R` contadores; usa `valor - mínimo` como índice para admitir negativos.
3. Cuenta las apariciones y reconstruye una lista en orden ascendente.

Si la entrada está vacía devuelve `[]`. Un rango grande exige memoria
proporcional a `R` aunque haya pocos elementos: por ejemplo, `[-10**9, 10**9]`
no es una entrada práctica para esta técnica. No se convierte silenciosamente
a otro algoritmo cuando el rango es grande.

## Representación visual

```text
Merge Sort:  [4, 1, 3, 2] -> [4, 1] [3, 2]
                              [1, 4] [2, 3] -> [1, 2, 3, 4]

Quick Sort:  [4, 2, 3, 2, 1], pivote 2 -> [1] [2, 2] [4, 3]
                                                     ↓
                                                   [3, 4]

Counting Sort: [-1, 2, -1, 0]
valor:          -1   0   1   2
frecuencia:      2   1   0   1  -> [-1, -1, 0, 2]
```

## Cuándo usar y cuándo evitar cada ordenamiento

- **Merge Sort:** útil si necesitas estabilidad y O(n log n) garantizado;
  evita su memoria auxiliar O(n) cuando no puedas reservarla.
- **Quick Sort:** útil para estudiar particiones y entradas con repetidos;
  evita depender de un límite temporal determinista O(n log n).
- **Counting Sort:** útil para muchos enteros en un rango pequeño; evita
  rangos enormes o datos no enteros.
- **`sorted` / `list.sort`:** en aplicaciones Python suele ser preferible la
  implementación integrada, estable y optimizada; `sort` modifica la lista.

## Trampas y casos borde

- **Límites de partición:** usa intervalos semiabiertos `[inicio, fin)` y
  comprueba que cada subproblema excluya la región igual al pivote.
- **Duplicados:** la partición de tres vías evita tratarlos repetidamente.
- **Números negativos en conteo:** desplaza cada índice por el valor mínimo.
- **Rango desproporcionado:** estima `R` antes de reservar contadores.
- **Confundir espacio auxiliar con salida:** ambas listas ocupan memoria,
  aunque la tabla las contabilice por separado.

## Aplicaciones en ingeniería de software

- Ordenar registros para generar informes o preparar búsquedas binarias.
- Mezclar lotes ordenados en procesamiento externo de datos.
- Contar y ordenar categorías numéricas pequeñas en métricas o inventarios.

## Preguntas de entrevista

- **¿Quick Sort garantiza O(n log n)?** No; esa es su expectativa con pivotes
  aleatorios, pero su peor caso es O(n²).
- **¿Counting Sort ordena cualquier objeto?** No directamente: requiere claves
  enteras y un rango suficientemente pequeño.
- **¿Por qué Merge Sort puede ser estable?** Porque ante igualdad conserva
  primero el elemento procedente de la mitad izquierda.

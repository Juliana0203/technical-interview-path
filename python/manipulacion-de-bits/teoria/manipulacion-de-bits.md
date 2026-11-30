# Manipulación de bits (Bit Manipulation, Bitwise Operations y máscaras) en Python

**Idea central:** La manipulación de bits usa operaciones sobre enteros para
consultar o modificar indicadores y máscaras. En Python, AND, OR y XOR cuestan
O(B) para enteros de B dígitos internos; con ancho fijo se modelan como O(1).

- **Fecha de generación:** 2026-11-30
- **Lenguaje principal:** Python
- **Estado:** Tema completado

## Definición y operadores bit a bit en Python

La manipulación de bits representa y transforma valores enteros mediante sus bits. Cada posición binaria representa una potencia de dos: el bit menos significativo tiene peso `2⁰`, el siguiente `2¹`, y así sucesivamente. Las operaciones bit a bit trabajan sobre las representaciones binarias de sus operandos.

Python almacena los enteros con precisión arbitraria: no se limitan a 32 o 64 bits. Por eso, una operación sobre un entero grande puede procesar varios dígitos internos. En entrevistas suele asumirse que los enteros caben en una palabra de máquina; en Python, las complejidades de la tabla indican también el costo según el tamaño del entero.

| Operador | Operación | Ejemplo |
|---|---|---|
| `&` | AND: el resultado es 1 si ambos bits son 1 | `0b1100 & 0b1010 == 0b1000` |
| `\|` | OR: el resultado es 1 si al menos un bit es 1 | `0b1100 \| 0b1010 == 0b1110` |
| `^` | XOR: el resultado es 1 si los bits son distintos | `0b1100 ^ 0b1010 == 0b0110` |
| `~` | NOT: invierte los bits | `~5 == -6` |
| `<<` | Desplaza a la izquierda; equivale a multiplicar por `2ⁿ` | `3 << 2 == 12` |
| `>>` | Desplaza a la derecha; para no negativos equivale a dividir entre `2ⁿ` | `12 >> 2 == 3` |

En Python, los enteros negativos se comportan como si tuvieran una extensión infinita de bits de signo. Por ejemplo, `~x == -x - 1`. Cuando un problema exige un ancho fijo, como 8 o 32 bits, hay que limitar explícitamente el valor con una máscara:

```python
mascara_32_bits = (1 << 32) - 1
unsigned = valor & mascara_32_bits
```

### Máscaras de bits en Python

Una máscara es un entero cuyos bits seleccionados representan estados, permisos o características. Para la posición `i`, se construye con `1 << i`:

```python
bit = 1 << i
esta_activo = bool(valor & bit)
activado = valor | bit
desactivado = valor & ~bit
alternado = valor ^ bit
```

Las máscaras permiten guardar varios indicadores en un solo entero. Por ejemplo, se pueden combinar permisos con OR y comprobar varios de una vez con AND. También son útiles para representar subconjuntos cuando cada elemento tiene asignada una posición.

## Operaciones y complejidad de bits en Python

Sea `B` la cantidad de dígitos internos necesarios para representar el entero (proporcional a su cantidad de bits). Para una palabra de tamaño fijo, las operaciones bit a bit se suelen considerar `O(1)`; en Python, los enteros grandes hacen que su costo y almacenamiento dependan de `B`.

| Operación | Descripción | Tiempo promedio | Peor caso | Espacio auxiliar |
|---|---|---:|---:|---:|
| AND, OR, XOR, NOT | Combinar o invertir bits | `O(B)` | `O(B)` | `O(B)` para el resultado |
| Desplazamiento | Mover bits `k` posiciones | `O(B + k)` | `O(B + k)` | `O(B + k)` para el resultado |
| Leer un bit | Consultar una posición | `O(B)` | `O(B)` | `O(B)` para temporales |
| Establecer, limpiar o alternar un bit | Crear una máscara para la posición `i` | `O(B + I)` | `O(B + I)` | `O(B + I)` para máscara y resultado |
| Comprobar potencia de dos | Verificar `n > 0` y `n & (n - 1) == 0` | `O(B)` | `O(B)` | `O(B)` para operaciones intermedias |
| Contar bits activos (Kernighan) | Eliminar el bit activo menos significativo por iteración | `O(P·B)` | `O(B²)` | `O(B)` para enteros temporales |
| Recorrer todos los submáscaras de `m` bits | Visitar cada combinación de bits | `O(2ᵐ)` | `O(2ᵐ)` | `O(1)` si se procesan en línea |

Aquí `I` es el número de dígitos internos necesarios para la máscara `1 << i` y `P` es el número de bits activos. Cada iteración de Kernighan realiza operaciones de hasta `O(B)` sobre enteros arbitrariamente grandes; como `P` puede ser proporcional a `B`, el peor caso es `O(B²)`. Si se supone una palabra de ancho fijo, cada operación es constante y el conteo toma `O(P)` iteraciones. El espacio de los enteros temporales también crece con su tamaño.

## Manipulación de bits paso a paso en Python

### Consultar, establecer, limpiar y alternar un bit en Python

Para consultar el bit `i`, se desplaza el valor `i` posiciones a la derecha y se conserva el último bit con `& 1`. Para establecerlo, se combina con `1 << i` usando OR. Para limpiarlo se usa AND con el complemento de esa máscara; para alternarlo se usa XOR.

```python
value = 0b1010
index = 1

is_set = (value >> index) & 1       # 1
set_value = value | (1 << index)    # 0b1010
clear_value = value & ~(1 << index) # 0b1000
toggle_value = value ^ (1 << index)# 0b1000
```

Se permiten índices desde cero. En la implementación de este tema, un índice negativo genera `ValueError`. Los valores negativos sí se pueden consultar y modificar siguiendo la semántica de enteros de Python; para limitar el resultado a un ancho fijo, se debe aplicar una máscara de ancho.

### Comprobar una potencia de dos con bits en Python

Una potencia positiva de dos tiene un solo bit activo. Si se resta uno, ese bit se vuelve cero y todos los bits menos significativos se vuelven uno. Por eso, `n & (n - 1)` vale cero únicamente para potencias positivas de dos. El control `n > 0` es necesario porque cero no es una potencia de dos.

### Contar bits activos con Kernighan en Python

La operación `n & (n - 1)` elimina el bit activo menos significativo. Se repite hasta que `n` es cero y se cuenta cada iteración. El método funciona para enteros no negativos; para negativos se necesitaría fijar primero un ancho, porque su representación de signo se extiende indefinidamente.

### Máscaras de bits de ancho fijo en Python

Para un ancho `w > 0`, `(1 << w) - 1` contiene `w` bits activos. Aplicar `value & mask` conserva los `w` bits menos significativos y produce la representación sin signo del valor módulo `2ʷ`. Esto es especialmente importante al simular operaciones de 32 bits en Python.

## Cuándo usar o evitar bits en Python

**Úsalos cuando:**

- el enunciado requiere XOR, máscaras, subconjuntos o manipulación de flags;
- se necesita contar bits activos o comprobar propiedades binarias;
- una representación compacta de estados simplifica un algoritmo;
- el ancho de bits está explícito, como en problemas de 32 bits.

**Evítalos cuando:**

- una lista, un conjunto o un diccionario hace la intención mucho más clara;
- el dominio puede superar el ancho elegido y no se controla el desbordamiento;
- la solución depende de supuestos de representación que Python no garantiza, como un entero nativo fijo;
- el código se vuelve difícil de revisar sin una mejora medible de claridad o rendimiento.

Para un número pequeño de indicadores, un `set` o un `dict` puede ser más legible. Las máscaras suelen convenir cuando los estados son pocos, discretos y tienen posiciones estables.

## Patrones de bits frecuentes en entrevistas de Python

- **XOR para cancelar duplicados:** `x ^ x == 0` y `x ^ 0 == x`; el orden de los operandos no importa.
- **Eliminar el bit activo menos significativo:** `n & (n - 1)`.
- **Aislar el bit activo menos significativo:** `n & -n`, para `n > 0`.
- **Comprobar si un valor es par:** `(n & 1) == 0`.
- **Enumerar submáscaras no vacías:** iniciar en `sub = mask` y actualizar `sub = (sub - 1) & mask` hasta llegar a cero. El costo total es `O(2ᵐ)` para una máscara con `m` bits activos.
- **Representar un subconjunto:** asignar cada elemento a una posición y activar su bit en una máscara.

## Errores comunes de manipulación de bits en Python

1. Olvidar que `~x` no invierte un ancho fijo: en Python, `~5` es `-6`.
2. No validar que un índice o ancho sea no negativo o positivo, según corresponda.
3. Usar `n & (n - 1) == 0` sin comprobar `n > 0`.
4. Contar bits en un entero negativo sin convertirlo primero a un ancho fijo.
5. Confundir XOR (`^`) con exponenciación: en Python, `^` es XOR y `**` es potencia.
6. Desplazar por una cantidad negativa, lo cual genera `ValueError`.

## Representación visual de máscaras de bits en Python

Una máscara funciona como una plantilla que deja pasar solo las casillas
marcadas. Para consultar el bit 1 de `0b1010`:

```text
Posición:       3 2 1 0
Valor:          1 0 1 0    0b1010
Máscara:        0 0 1 0    1 << 1
AND:            0 0 1 0    resultado distinto de cero: bit activo
```

## Trampas y casos borde de bits en Python

Para evitar los errores enumerados arriba:

- **Ancho y signo:** usa `valor & ((1 << ancho) - 1)` cuando se requiera una
  representación de ancho fijo y valida que el ancho sea positivo.
- **Índices y desplazamientos:** valida que sean no negativos antes de desplazar;
  comprueba también la posición cero.
- **Potencias y conteo:** exige `n > 0` para la prueba de potencia de dos y,
  para contar bits de un negativo, fija primero un ancho.
- **Operadores y precedencia:** `^` es XOR, no potencia (`**`); usa paréntesis
  explícitos, por ejemplo `(valor & mascara) == mascara`.

## Aplicaciones de bits en Python y sistemas

- Guardar y comprobar permisos representados como indicadores binarios.
- Interpretar campos de protocolos y formatos binarios de ancho definido.
- Representar subconjuntos pequeños en algoritmos de búsqueda o programación
  dinámica.

## Preguntas de entrevista sobre bits en Python

- **¿Por qué `~5` es `-6`?** Python trata los negativos como si su signo se
  extendiera indefinidamente; para todo entero `x`, `~x == -x - 1`.
- **¿Cómo se comprueba una potencia de dos?** Verifica que `n > 0` y que
  `(n & (n - 1)) == 0`.
- **¿Cómo se conservan solo 32 bits?** Aplica la máscara
  `valor & ((1 << 32) - 1)` para obtener esos bits como entero sin signo.

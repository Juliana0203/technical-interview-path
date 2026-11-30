# Tablas hash (Hash Tables y Hash Maps) en Python

**Idea central:** Una tabla hash asocia claves con valores para buscar y
actualizar datos rápidamente. En Python, la búsqueda suele costar O(1)
en promedio y puede degradarse a O(n) con colisiones.

Una **Tabla Hash** (conocida como `dict` en Python, `HashMap` en Java o `Dictionary` en C#) es una estructura de datos fundamental que almacena información en formato de **Pares Clave-Valor (Key-Value)**. Es una de las herramientas más potentes en ciencias de la computación debido a su velocidad para recuperar información.

---

## Métodos y complejidad de tablas hash en Python

| Operación | Descripción | Complejidad Promedio | Complejidad en el Peor Caso |
| :--- | :--- | :--- | :--- |
| `put(key, value)` / `dict[key] = val` | Inserta o actualiza un par clave-valor. | $O(1)$ | $O(N)$ |
| `get(key)` / `dict[key]` | Obtiene el valor asociado a una clave. | $O(1)$ | $O(N)$ |
| `remove(key)` / `del` | Elimina una clave y su valor asociado. | $O(1)$ | $O(N)$ |
| `contains(key)` / `in` | Verifica si una clave existe en la tabla. | $O(1)$ | $O(N)$ |

---

## Funcionamiento de tablas hash en Python

### 1. Funcionamiento interno de una tabla hash en Python
A diferencia de un array normal (donde buscas por un índice numérico secuencial), una tabla hash utiliza una **Función Hash (Hash Function)**:
1. Le pasas una **Clave** (por ejemplo, el string `"Ana"`).
2. La función hash procesa la clave y genera un código hash; distintas claves pueden compartirlo.
3. Este número se utiliza para calcular el índice exacto en un array subyacente de memoria donde se guardará el **Valor**.
4. Como resultado, la computadora va directamente a esa posición sin tener que recorrer toda la estructura, logrando un tiempo constante $O(1)$.

### 2. Colisiones y peor caso O(n) de tablas hash en Python
* **Colisión:** Como el espacio de posibles claves es infinito pero la memoria del array es finita, puede ocurrir que dos claves distintas generen el mismo índice hash.
* **Solución (Encadenamiento / Chaining):** Las buenas implementaciones guardan una pequeña lista de elementos en esa misma posición si ocurre una colisión.
* **Peor Caso ($O(N)$):** Si la función hash es deficiente o demasiadas claves colisionan en la misma posición, la tabla hash se degrada y se comporta como una lista enlazada, donde buscar un elemento requiere recorrerlos todos.

La implementación local usa encadenamiento y duplica la capacidad cuando la
ocupación supera el 75 %. Por ello, `put` tiene costo promedio **amortizado**
$O(1)$ si los hashes se distribuyen bien; una inserción que redimensiona puede
costar $O(N)$. `get` y `remove` lanzan `KeyError` si la clave no existe.
Las claves deben ser hashables y mantener un hash estable. La tabla de arriba
también describe `contains` como concepto, pero no está implementado en este módulo.

## Cuándo usar o evitar tablas hash en Python

Usa una tabla hash para recuperar valores por clave sin recorrer todos los
elementos. Si necesitas mantener las claves ordenadas o hacer consultas de
rango, un árbol de búsqueda balanceado puede ser más apropiado. Los métodos
trabajan con referencias a objetos, mientras las cubetas ocupan espacio adicional
proporcional a la capacidad de la tabla.

---

## Representación visual de tablas hash en Python

La función hash actúa como un clasificador que asigna cada clave a una cubeta.
Este ejemplo usa índices hipotéticos para mostrar una colisión:

```text
"Ana"  -> hash -> índice 1
"Luis" -> hash -> índice 1   cubeta 1: [("Ana", 10), ("Luis", 20)]
"Eva"  -> hash -> índice 2   cubeta 2: [("Eva", 30)]
```

La implementación local resuelve la colisión guardando ambas parejas en la
misma cubeta y comparando sus claves. El esquema no representa el mecanismo
interno exacto de `dict`.

## Trampas y casos borde de tablas hash en Python

- **Suponer que hash igual significa clave igual:** compara las claves dentro
  de la cubeta; prueba dos claves distintas que colisionen.
- **Confundir clave ausente con valor `None`:** comprueba la pertenencia por
  separado cuando `None` sea un valor válido.
- **Usar claves no hashables o con hash cambiante:** usa claves hashables y
  estables mientras permanezcan en la tabla.
- **Ignorar el redimensionamiento:** redistribuye todas las parejas al cambiar
  la capacidad y distingue el costo amortizado del de una inserción concreta.
- **No definir la ausencia:** la implementación local lanza `KeyError` en
  `get` y `remove`; maneja esa excepción cuando corresponda.

## Aplicaciones de tablas hash en Python y sistemas

- Asociar identificadores de usuarios con sus perfiles en memoria.
- Construir cachés para recuperar resultados por clave.
- Contar frecuencias de palabras o eventos mediante un diccionario.

## Preguntas de entrevista sobre tablas hash en Python

- **¿Qué es una colisión?** Es cuando claves distintas se asignan a la misma
  posición; la implementación local las guarda en una misma cubeta.
- **¿Una búsqueda siempre cuesta O(1)?** No; O(1) es esperado con buena
  distribución, mientras las colisiones pueden llevar el costo a O(n).
- **¿El `get` local funciona igual que `dict.get`?** No; el módulo local
  lanza `KeyError` si falta la clave, mientras `dict.get` devuelve un valor
  predeterminado, `None` por defecto.

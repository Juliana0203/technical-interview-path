# Complejidad algorítmica y notación Big O en Python

**Idea central:** Big O describe una cota del crecimiento del costo de un
algoritmo para comparar soluciones en Python. Por ejemplo, recorrer una lista
cuesta O(n) y buscar por mitades en una lista ordenada cuesta O(log n).

Un **algoritmo** es un conjunto de instrucciones bien definidas para resolver un problema en específico. Debido a que hay varias maneras de resolver un problema, debe haber una manera de evaluar estas soluciones o algoritmos en términos de rendimiento y eficiencia. 


La **Notación Big O** es una métrica en lenguaje matemático que se utiliza en ciencias de la computación para describir cómo crece el tiempo de ejecución (complejidad temporal) o el consumo de memoria (complejidad espacial) de un algoritmo a medida que el tamaño de los datos de entrada ($n$) aumenta.

En palabras simples, la notación Big O no proporciona una medición exacta del tiempo de ejecución: expresa una cota superior del crecimiento de una función de costo. Puede aplicarse al mejor, al promedio o al peor caso, siempre que se indique cuál se analiza.

En términos matemáticos, describe el límite de una función cuando los argumentos de entrada tienden al infinito o a un valor en particular.

---

## Importancia de Big O para algoritmos en Python
* **Independencia del hardware:** Permite estimar y analizar la eficiencia de un código en diferentes conjuntos de entradas, sin importar si se ejecuta en una supercomputadora o en un teléfono móvil antiguo.
* **Escalabilidad:** Muestra cómo se comportará tu software cuando los datos crezcan exponencialmente (de 10 elementos a 10,000,000).
---

## Gráfico de complejidad Big O en Python
El gráfico Big O es una notación asintótica que se usa para expresar la complejidad d eun algoritmo o su rendimiento en función del tamaño de entrada. Esto ayuda a los programadores a identificar y compreder completamente el peor de los casos y el tiempo de ejecución o la memoria requeria de un algoritmo.

En el PDF [big-o-cheatsheet](../recursos/big-o-cheatsheet.pdf) se encuentra la gráfica ilustrada.


## Órdenes de complejidad Big O comunes en Python

### 1. $O(1)$ — Tiempo constante en Python
* **Qué significa:** El tiempo de ejecución no cambia sin importar el tamaño de los datos de entrada. Estas funciones son muy escalables y se puede determinar que el tiempo de ejecución siempre serña parecido en cualquier ejecución.
* **Ejemplo en Python:** Acceder a un elemento de un diccionario por su clave o leer el primer elemento de una lista por su índice.
```python
def obtener_primer_elemento(lista):
  """Siempre hace una sola operación de acceso por índice,

  sin importar si la lista tiene 5 o 5 millones de elementos.
  """
  if not lista:
    return None
  return lista[0]  # O(1) temporal, O(1) espacial
```

### 2. $O(Log  n)$ — Tiempo logarítmico en Python
* **Qué significa:** El tiempo de ejecución depende del logaritmo del tamaño de la entrada de datos. Por ejemplo, los algoritmos que dividen los datos de entrada en mitades siguen esta notación.
* **Ejemplo en Python:** La búsqueda binaria, en la que dividimos la lista inicial por la mitad recursivamente hasta encontrar el valor que buscamos es un ejemplo de tiempo logarítmico.
```python
def busqueda_binaria(lista_ordenada, objetivo):
  """Busca un elemento dividiendo el espacio de búsqueda a la mitad

  en cada iteración. Su complejidad es O(log N).
  """
  izquierda = 0
  derecha = len(lista_ordenada) - 1

  while izquierda <= derecha:
    medio = (izquierda + derecha) // 2

    if lista_ordenada[medio] == objetivo:
      return medio  # ¡Encontrado!
    elif lista_ordenada[medio] < objetivo:
      izquierda = medio + 1  # Descartamos la mitad izquierda
    else:
      derecha = medio - 1  # Descartamos la mitad derecha

  return -1  # No encontrado
```

### 3. $O(n)$ — Tiempo lineal en Python
* **Qué significa:** El tiempo para ejecutar estas funciones depende directamente del tamaño de los datos de entrada ($n$). Cuantos más elementos se añadan al procesamiento, el tiempo de ejecución se incrementará proporcionalmente. 
* **Ejemplo en Python:** Las funciones que usan bucles para recorrer los elementos siguen la notación de tiempo lineal.
```python
def encontrar_maximo(lista):
  """Recorre toda la lista una sola vez.

  Si duplicas los elementos, el tiempo de ejecución se duplica.
  """
  if not lista:
    return None

  max_val = lista[0]
  for numero in lista:  # Se ejecuta N veces
    if numero > max_val:
      max_val = numero
  return max_val
```

### 4. $O(n^2)$ — Tiempo cuadrático en Python
* **Qué significa:** El crecimiento cuadrático es polinómico, no exponencial, y suele observarse cuando dos bucles recorren una cantidad proporcional a la entrada. Se debe controlar correctamente la cantidad de elementos de entrada que tienen estos algoritmos, ya que el tiempo de ejecución puede crecer rápidamente.
* **Ejemplo en Python:** Involucra bucles anidados donde cada elemento se procesa en función de todos los demás.
```python
def buscar_duplicados_fuerza_bruta(lista):
  """Compara cada elemento con todos los demás usando bucles anidados.

  Si N es 1,000, hará alrededor de 1,000,000 de operaciones.
  """
  pares = []
  n = len(lista)
  for i in range(n):  # N veces
    for j in range(i + 1, n):  # N veces en promedio
      if lista[i] == lista[j]:
        pares.append((lista[i], lista[j]))
  return pares
```


### 5. $O(2^n)$ — Tiempo exponencial en Python
* **Qué significa:** Expresa las funciones cuyo tiempo de ejecución se dobla con cada elemento que añadimos al dataset de entrada
* **Ejemplo en Python:** Las funciones que implementan cálculos recursivos con fuerza bruta siguen esta notación, debemos evitar su uso o limitarlo a conjuntos de entrada pequeños para que el tiempo de ejecución sea razonable.
```python
def fibonacci_recursivo_ingenuo(n):
  """Calcula el n-ésimo número de Fibonacci de forma recursiva pura.

  Cada llamada genera dos ramas adicionales, creando un árbol de llamadas de O(2^N).
  """
  if n <= 1:
    return n
  return fibonacci_recursivo_ingenuo(n - 1) + fibonacci_recursivo_ingenuo(n - 2)
```

## Representación visual de Big O en Python

Piensa en el costo como el número de casillas que revisas al aumentar el
tamaño de la entrada. Esta comparación cuenta operaciones simplificadas:

```text
Tamaño n       O(1)       O(n)       O(n²)       O(2ⁿ)
   2             1           2            4            4
   4             1           4           16           16
   8             1           8           64          256
```

Son ejemplos de funciones de crecimiento, no tiempos medidos ni conteos exactos
de todos los algoritmos que pertenecen a esas categorías.

## Trampas al analizar complejidad Big O en Python

- **Confundir cota con caso:** Big O describe una cota superior; especifica si
  analizas el mejor, el promedio o el peor caso.
- **Llamar exponencial a O(n²):** el cuadrado es polinómico; compara con
  O(2ⁿ), donde la variable aparece en el exponente.
- **Contar bucles sin sus límites:** dos bucles anidados no siempre cuestan
  O(n²); suma las iteraciones reales, incluidos límites variables.
- **Olvidar memoria auxiliar:** cuenta copias, estructuras adicionales y
  llamadas recursivas por separado del tiempo y de la entrada.
- **Ignorar el tamaño de las operaciones:** en Python, cortar una lista o
  trabajar con enteros muy grandes puede costar más que O(1).

## Aplicaciones de Big O en Python y sistemas

- Comparar estrategias de búsqueda cuando crece el número de registros.
- Estimar memoria para procesar archivos o colecciones de gran tamaño.
- Detectar operaciones costosas al diseñar un servicio que debe escalar.

## Preguntas de entrevista sobre Big O en Python

- **¿Big O mide segundos exactos?** No; describe una cota del crecimiento
  del costo a medida que aumenta la entrada.
- **¿Dos bucles anidados siempre son O(n²)?** No; depende de cuántas veces
  se ejecuta cada uno y de sus límites.
- **¿O(n²) es exponencial?** No; es polinómica. Una función como O(2ⁿ) sí
  es exponencial.


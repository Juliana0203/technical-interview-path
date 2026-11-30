# Árboles binarios y de búsqueda (Binary Trees y BST) en Python

**Idea central:** Un BST organiza valores en nodos para buscarlos y recorrerlos
en orden. En Python, buscar cuesta O(log n) si está balanceado y O(n) si se
degenera; recorrer todos los nodos cuesta O(n).

## Definición y memoria de árboles binarios en Python

Un árbol binario es una jerarquía de nodos con hasta dos hijos, como un árbol
genealógico en el que cada persona tiene hasta dos descendientes. En Python cada
nodo es un objeto con referencias a sus hijos; los nodos no necesitan estar
contiguos. En un BST, todos los valores del subárbol izquierdo son menores que
el nodo y los del derecho mayores. La [implementación](../arboles-binarios-y-bst.py)
no admite duplicados ni se balancea automáticamente.

## Operaciones y complejidad de BST en Python

Con `n` nodos y altura `h`, `h = O(log n)` si el árbol está balanceado y
`h = O(n)` si se degenera. El promedio indicado supone un árbol de altura
logarítmica; no está garantizado para cualquier orden de inserción.

| Operación | Descripción | Promedio balanceado | Peor caso | Espacio auxiliar |
|---|---|---:|---:|---:|
| `insert` | Inserta una hoja, ignora duplicados | O(log n) | O(n) | O(1) |
| `contains` | Compara y desciende | O(log n) | O(n) | O(1) |
| `remove` | Elimina y reconecta | O(log n) | O(n) | O(1) |
| `inorder` | Recorre izquierda, raíz, derecha | O(n) | O(n) | O(n), incluida salida |

## Funcionamiento y casos borde de BST en Python

1. **Insertar y buscar:** compara con la raíz y elige izquierda o derecha hasta
   encontrar el valor o una referencia vacía. En un árbol vacío, la inserción
   crea la raíz. Insertar un duplicado devuelve `False`.
2. **Eliminar:** si no existe devuelve `False`. Para una hoja, retira el enlace;
   con un hijo, conecta el padre con ese hijo; con dos hijos, copia el mínimo del
   subárbol derecho y elimina ese sucesor, que tiene como máximo un hijo.
3. **Inorder:** usa una pila para descender a la izquierda; luego visita el nodo
   y continúa por la derecha. Un BST válido produce valores ordenados.

```python
# Insertar 5, 3, 7: el recorrido inorder es [3, 5, 7].
```

## Cuándo usar o evitar un BST en Python

Un BST permite buscar, insertar y recorrer ordenadamente. Si se garantiza
balance, sirve para consultas de rango. Evita asumir `O(log n)` en el árbol
simple: insertar valores ordenados puede producir una cadena. Para búsqueda por
clave sin orden, un diccionario suele ser más simple; para un mínimo frecuente,
un heap puede ser más apropiado.

## Representación visual de un BST en Python

Cada comparación es como elegir una rama en un árbol genealógico: en un BST se
va a la izquierda para valores menores y a la derecha para valores mayores.

```text
       5              Buscar 7:
      / \             7 > 5 -> derecha
     3   7            7 == 7 -> encontrado
    / \               inorder: 1, 3, 4, 5, 7
   1   4
```

Cada línea representa una referencia entre objetos; no exige nodos contiguos.

## Trampas y casos borde de BST en Python

- **Revisar solo el padre:** la regla del BST se aplica a todo el subárbol;
  al validar, propaga los límites inferior y superior.
- **Asumir balance automático:** inserciones ordenadas pueden formar una cadena;
  considera O(n) en el peor caso o usa un árbol balanceado.
- **Perder ramas al eliminar:** distingue hoja, un hijo y dos hijos; reconecta
  el subárbol y comprueba también la eliminación de la raíz.
- **Ignorar vacío y duplicados:** verifica `raíz is None` y define la política
  de duplicados; la implementación local no los inserta.

## Aplicaciones de árboles y BST en Python y sistemas

- Mantener índices ordenados y consultas de rango mediante árboles balanceados.
- Representar expresiones matemáticas o la estructura de un programa.
- Organizar jerarquías, como categorías y subcategorías de un catálogo.

## Preguntas de entrevista sobre BST en Python

- **¿Todo árbol binario es un BST?** No; un BST también debe respetar el
  orden de todos los valores de sus subárboles.
- **¿Buscar siempre cuesta O(log n)?** No; en un árbol sin balance puede
  costar O(n).
- **¿Qué produce el recorrido inorder de un BST?** Sus valores en orden
  ascendente, si se respeta la regla de búsqueda.

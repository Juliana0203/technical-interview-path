# Árboles AVL y validación de BST en Python | Balanced Trees

**Idea central:** Un árbol AVL es un árbol binario de búsqueda (BST) que
mantiene la diferencia de alturas de sus hijos entre -1 y 1 en cada nodo.
Gracias a ese balance, búsqueda, inserción y eliminación cuestan O(log n).

## Definición y funcionamiento interno

Imagina una estantería donde los libros menores quedan a la izquierda y los
mayores a la derecha. Si siempre se añaden a un solo lado, encontrar un libro
puede requerir revisar toda la estantería. Un AVL reorganiza las ramas para
mantenerlas equilibradas, sin alterar el orden de los valores.

Cada nodo contiene un entero, referencias a sus hijos y su altura almacenada.
Los objetos no tienen que estar contiguos en memoria. Definimos altura de
árbol vacío como 0 y de hoja como 1; el factor de balance es
`altura(izquierda) - altura(derecha)`. El AVL exige valores únicos en esta
implementación: insertar duplicados no cambia el árbol.

## Operaciones y complejidad de AVL y BST

`n` es el número de nodos y `h` la altura. Espacio auxiliar excluye el
almacenamiento del árbol y la lista de salida.

| Operación | Descripción | Tiempo promedio | Peor tiempo | Espacio auxiliar |
|---|---|---:|---:|---:|
| Buscar en AVL | Seguir comparaciones izquierda/derecha | O(log n) | O(log n) | O(1) |
| Insertar en AVL | Insertar, actualizar alturas y rotar | O(log n) | O(log n) | O(log n) por recursión |
| Eliminar en AVL | Eliminar, actualizar alturas y rotar | O(log n) | O(log n) | O(log n) por recursión |
| Rotación izquierda/derecha | Reorganizar un enlace local | O(1) | O(1) | O(1) |
| Recorrido inorder | Producir valores ordenados | O(n) | O(n) | O(h), más O(n) de salida |
| Validar BST arbitrario | Comparar con límites heredados | O(n) | O(n) | O(h) |
| Validar balance arbitrario | Calcular alturas de abajo arriba | O(n) | O(n) | O(h) |

El AVL almacena O(n) nodos y alturas. Un BST **no balanceado** puede tener
altura n y operaciones O(n); no basta con que cada nodo tenga como máximo dos
hijos para garantizar O(log n).

## Inserción, búsqueda y rotaciones en un AVL

1. **Buscar:** compara el valor con el nodo actual; baja a la izquierda si
   es menor y a la derecha si es mayor. Si llegas a `None`, no existe.
2. **Insertar:** busca el lugar como en un BST. Una hoja nueva tiene altura 1;
   al volver por la ruta, actualiza cada altura con `1 + max(izquierda, derecha)`.
   Si ya existe el valor, la operación devuelve `False`.
3. **Rebalancear:** calcula el factor. Con factor mayor que 1, rota a la
   derecha; con factor menor que -1, rota a la izquierda. Si el hijo pesado
   está inclinado hacia el lado contrario, primero rota ese hijo.

| Caso | Forma de la rama pesada | Corrección |
|---|---|---|
| LL | izquierda del hijo izquierdo | rotación derecha |
| RR | derecha del hijo derecho | rotación izquierda |
| LR | derecha del hijo izquierdo | izquierda en hijo; derecha en nodo |
| RL | izquierda del hijo derecho | derecha en hijo; izquierda en nodo |

Una rotación mueve referencias entre nodos cercanos y recalcula sus alturas de
abajo arriba. Conserva el orden inorder. Puede cambiar la raíz del subárbol.

## Eliminación y validación estructural

Para eliminar una hoja se retira su referencia; para un nodo con un hijo se
promueve ese hijo. Con dos hijos se reemplaza el valor por su **sucesor
inorder**, el menor valor del subárbol derecho, y se elimina ese sucesor.
Luego se actualizan alturas y rebalancea cada antepasado. Eliminar un valor
ausente devuelve `False`; eliminar del árbol vacío también.

Para validar un BST no basta comparar cada nodo con sus hijos: cada valor debe
respetar también los límites impuestos por todos sus antepasados. Un límite
inferior o superior ausente se representa con `None`; se usan desigualdades
estrictas, por lo que duplicados no son válidos.

Para validar balance, calcula alturas desde las hojas mediante una pila
iterativa que recuerda el estado de cada nodo. Si encuentra un subárbol
desbalanceado, termina; así cada nodo se procesa una vez.
Un árbol vacío es un BST válido y está balanceado. El validador supone un
árbol finito sin ciclos ni nodos compartidos. Usar una pila evita el límite
de recursión de Python para árboles arbitrarios profundos.

## Representación visual: rotación AVL derecha

```text
       30 (desbalance)          20
      /                        /  \
     20        rotar ->       10  30
    /
   10

inorder antes y después: [10, 20, 30]
```

En LR y RL hacen falta dos rotaciones; por ejemplo, insertar 30, 10, 20
primero rota 10 hacia la izquierda y después 30 hacia la derecha.

## Cuándo usar y cuándo evitar un AVL

Usa AVL cuando necesites valores ordenados y búsquedas, inserciones y
eliminaciones con límite logarítmico garantizado. Para búsquedas exactas sin
orden, un `set` o `dict` suele ser más simple y tiene O(1) esperado, no
garantizado. Para una lista pequeña y estática, ordenar una lista y usar
`bisect` puede resultar más sencillo; insertar en ella puede costar O(n).
No confundas balance de altura con que ambos subárboles tengan igual cantidad
de nodos.

## Trampas y casos borde

- **Alturas desactualizadas:** recalcula primero el nodo que baja en la
  rotación y después el que sube.
- **Olvidar LR o RL:** revisa el factor del hijo pesado antes de rotar el padre.
- **Validar solo hijos inmediatos:** propaga límites de todos los antepasados.
- **Eliminar sin rebalancear:** actualiza y rebalancea cada nodo al regresar.
- **Duplicados y árbol vacío:** define su comportamiento; aquí los duplicados
  no se insertan y eliminar un valor ausente devuelve `False`.

## Aplicaciones en ingeniería de software

- Mantener índices ordenados en memoria con búsquedas de peor caso acotado.
- Gestionar rangos ordenados de eventos o intervalos mediante estructuras
  balanceadas adaptadas.
- Validar jerarquías y árboles de búsqueda en herramientas de análisis.

## Preguntas de entrevista

- **¿Todo BST es AVL?** No. Un AVL también exige balance local en cada nodo.
- **¿Una rotación cambia el orden inorder?** No; solo modifica enlaces y alturas.
- **¿Cómo se verifica el balance en O(n)?** Calculando alturas una vez por
  nodo desde las hojas, sin recalcular subárboles.

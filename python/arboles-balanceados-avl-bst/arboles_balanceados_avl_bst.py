"""Árbol AVL de enteros con inserción, eliminación y búsqueda."""

from __future__ import annotations


class Node:
    """Nodo AVL: valor único, hijos y altura almacenada."""

    def __init__(self, value: int) -> None:
        """Crea una hoja. Tiempo O(1); espacio O(1)."""
        self.value = value
        self.left: Node | None = None
        self.right: Node | None = None
        self.height = 1


def _height(node: Node | None) -> int:
    """Lee la altura almacenada. Tiempo O(1); espacio O(1)."""
    return node.height if node is not None else 0


def _update(node: Node) -> None:
    """Actualiza la altura del nodo. Tiempo O(1); espacio O(1)."""
    node.height = 1 + max(_height(node.left), _height(node.right))


def _balance(node: Node) -> int:
    """Calcula el factor de balance. Tiempo O(1); espacio O(1)."""
    return _height(node.left) - _height(node.right)


def _rotate_right(root: Node) -> Node:
    """Rota hacia la derecha un nodo con hijo izquierdo. Tiempo y espacio O(1)."""
    child = root.left
    if child is None:
        raise ValueError("La rotación derecha requiere un hijo izquierdo.")
    root.left = child.right
    child.right = root
    _update(root)
    _update(child)
    return child


def _rotate_left(root: Node) -> Node:
    """Rota hacia la izquierda un nodo con hijo derecho. Tiempo y espacio O(1)."""
    child = root.right
    if child is None:
        raise ValueError("La rotación izquierda requiere un hijo derecho.")
    root.right = child.left
    child.left = root
    _update(root)
    _update(child)
    return child


def _rebalance(node: Node) -> Node:
    """Actualiza y rebalancea un nodo AVL. Tiempo y espacio O(1)."""
    _update(node)
    factor = _balance(node)
    if factor > 1:
        assert node.left is not None
        if _balance(node.left) < 0:
            node.left = _rotate_left(node.left)
        return _rotate_right(node)
    if factor < -1:
        assert node.right is not None
        if _balance(node.right) > 0:
            node.right = _rotate_right(node.right)
        return _rotate_left(node)
    return node


def _insert(node: Node | None, value: int) -> tuple[Node, bool]:
    """Inserta y rebalancea. Tiempo O(log n); espacio O(log n)."""
    if node is None:
        return Node(value), True
    if value == node.value:
        return node, False
    if value < node.value:
        node.left, inserted = _insert(node.left, value)
    else:
        node.right, inserted = _insert(node.right, value)
    return _rebalance(node), inserted


def _delete(node: Node | None, value: int) -> tuple[Node | None, bool]:
    """Elimina y rebalancea. Tiempo O(log n); espacio O(log n)."""
    if node is None:
        return None, False
    if value < node.value:
        node.left, removed = _delete(node.left, value)
    elif value > node.value:
        node.right, removed = _delete(node.right, value)
    else:
        if node.left is None:
            return node.right, True
        if node.right is None:
            return node.left, True
        successor = node.right
        while successor.left is not None:
            successor = successor.left
        node.value = successor.value
        node.right, _ = _delete(node.right, successor.value)
        removed = True
    return _rebalance(node), removed


class AVLTree:
    """Conjunto ordenado de enteros respaldado por un árbol AVL."""

    def __init__(self) -> None:
        """Inicializa un árbol vacío. Tiempo O(1); espacio O(1)."""
        self.root: Node | None = None

    def insert(self, value: int) -> bool:
        """Inserta si no existe. Tiempo O(log n); espacio auxiliar O(log n)."""
        self.root, inserted = _insert(self.root, value)
        return inserted

    def delete(self, value: int) -> bool:
        """Elimina si existe. Tiempo O(log n); espacio auxiliar O(log n)."""
        self.root, removed = _delete(self.root, value)
        return removed

    def contains(self, value: int) -> bool:
        """Busca un valor. Tiempo O(log n); espacio auxiliar O(1)."""
        current = self.root
        while current is not None:
            if value == current.value:
                return True
            current = current.left if value < current.value else current.right
        return False

    def inorder(self) -> list[int]:
        """Devuelve los valores ordenados. Tiempo O(n); espacio auxiliar O(log n)."""
        result: list[int] = []
        stack: list[Node] = []
        current = self.root
        while current is not None or stack:
            while current is not None:
                stack.append(current)
                current = current.left
            current = stack.pop()
            result.append(current.value)
            current = current.right
        return result


def is_valid_bst(root: Node | None) -> bool:
    """Valida límites heredados. Tiempo O(n); espacio auxiliar O(h)."""
    if root is None:
        return True
    stack: list[tuple[Node, int | None, int | None]] = [(root, None, None)]
    while stack:
        node, lower, upper = stack.pop()
        if (lower is not None and node.value <= lower) or (
            upper is not None and node.value >= upper
        ):
            return False
        if node.right is not None:
            stack.append((node.right, node.value, upper))
        if node.left is not None:
            stack.append((node.left, lower, node.value))
    return True


def is_balanced(root: Node | None) -> bool:
    """Valida balance sin usar alturas guardadas. Tiempo O(n); espacio O(h)."""
    if root is None:
        return True
    stack: list[tuple[Node, int, int]] = [(root, 0, 0)]
    height = 0
    while stack:
        node, stage, left_height = stack.pop()
        if stage == 0:
            stack.append((node, 1, 0))
            if node.left is not None:
                stack.append((node.left, 0, 0))
            else:
                height = 0
        elif stage == 1:
            stack.append((node, 2, height))
            if node.right is not None:
                stack.append((node.right, 0, 0))
            else:
                height = 0
        else:
            if abs(left_height - height) > 1:
                return False
            height = 1 + max(left_height, height)
    return True


if __name__ == "__main__":
    tree = AVLTree()
    for value in (30, 10, 20, 40, 50):
        assert tree.insert(value)
    assert not tree.insert(20)
    assert tree.inorder() == [10, 20, 30, 40, 50]
    assert tree.contains(30) and tree.delete(30)
    assert not tree.contains(30) and not tree.delete(99)
    assert tree.inorder() == [10, 20, 40, 50]
    assert is_valid_bst(tree.root) and is_balanced(tree.root)
    print("Árbol AVL: OK")

"""Árbol binario de búsqueda de enteros, sin duplicados."""

class Node:
    def __init__(self, value: int) -> None:
        """Crea un nodo sin hijos. Tiempo y espacio: O(1)."""
        self.value = value
        self.left: Node | None = None
        self.right: Node | None = None


class BinarySearchTree:
    def __init__(self) -> None:
        """Crea un árbol vacío. Tiempo y espacio: O(1)."""
        self.root: Node | None = None

    def insert(self, value: int) -> bool:
        """Inserta si no existe. Tiempo O(h), espacio O(1) adicional."""
        node = Node(value)
        if self.root is None:
            self.root = node
            return True
        current = self.root
        while True:
            if value == current.value:
                return False
            if value < current.value:
                if current.left is None:
                    current.left = node
                    return True
                current = current.left
            else:
                if current.right is None:
                    current.right = node
                    return True
                current = current.right

    def contains(self, value: int) -> bool:
        """Busca un valor. Tiempo O(h), espacio O(1)."""
        current = self.root
        while current is not None:
            if value == current.value:
                return True
            current = current.left if value < current.value else current.right
        return False

    def remove(self, value: int) -> bool:
        """Elimina un valor existente. Tiempo O(h), espacio O(1)."""
        parent: Node | None = None
        current = self.root
        while current is not None and current.value != value:
            parent = current
            current = current.left if value < current.value else current.right
        if current is None:
            return False
        if current.left is not None and current.right is not None:
            successor_parent = current
            successor = current.right
            while successor.left is not None:
                successor_parent = successor
                successor = successor.left
            current.value = successor.value
            parent, current = successor_parent, successor
        child = current.left if current.left is not None else current.right
        if parent is None:
            self.root = child
        elif parent.left is current:
            parent.left = child
        else:
            parent.right = child
        return True

    def inorder(self) -> list[int]:
        """Recorre en orden. Tiempo O(n); espacio O(n) incluida la salida."""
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


if __name__ == "__main__":
    tree = BinarySearchTree()
    for number in (5, 3, 7, 6, 8):
        assert tree.insert(number)
    assert not tree.insert(5)
    assert tree.contains(6)
    assert tree.remove(5)
    assert tree.inorder() == [3, 6, 7, 8]
    assert not tree.remove(5)
    print("BST: OK")

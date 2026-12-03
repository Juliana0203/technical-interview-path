"""Recorridos iterativos de árboles binarios: preorder, inorder, postorder y BFS."""

from collections import deque


class TreeNode:
    """Nodo binario con valor entero y referencias opcionales a sus hijos."""

    def __init__(
        self, value: int, left: "TreeNode | None" = None, right: "TreeNode | None" = None
    ) -> None:
        """Crea un nodo. Tiempo O(1); espacio O(1)."""
        self.value = value
        self.left = left
        self.right = right


def preorder(root: TreeNode | None) -> list[int]:
    """Raíz, izquierda, derecha. Tiempo O(n); espacio auxiliar O(h)."""
    if root is None:
        return []
    stack = [root]
    result: list[int] = []
    while stack:
        node = stack.pop()
        result.append(node.value)
        if node.right is not None:
            stack.append(node.right)
        if node.left is not None:
            stack.append(node.left)
    return result


def inorder(root: TreeNode | None) -> list[int]:
    """Izquierda, raíz, derecha. Tiempo O(n); espacio auxiliar O(h)."""
    stack: list[TreeNode] = []
    result: list[int] = []
    current = root
    while current is not None or stack:
        while current is not None:
            stack.append(current)
            current = current.left
        current = stack.pop()
        result.append(current.value)
        current = current.right
    return result


def postorder(root: TreeNode | None) -> list[int]:
    """Izquierda, derecha, raíz. Tiempo O(n); espacio auxiliar O(h)."""
    if root is None:
        return []
    stack = [(root, False)]
    result: list[int] = []
    while stack:
        node, visited = stack.pop()
        if visited:
            result.append(node.value)
        else:
            stack.append((node, True))
            if node.right is not None:
                stack.append((node.right, False))
            if node.left is not None:
                stack.append((node.left, False))
    return result


def level_order(root: TreeNode | None) -> list[list[int]]:
    """Visita por niveles. Tiempo O(n); espacio auxiliar O(w), sin salida."""
    if root is None:
        return []
    queue = deque([root])
    levels: list[list[int]] = []
    while queue:
        level: list[int] = []
        for _ in range(len(queue)):
            node = queue.popleft()
            level.append(node.value)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        levels.append(level)
    return levels


if __name__ == "__main__":
    root = TreeNode(1, TreeNode(2, TreeNode(4)), TreeNode(3))
    assert preorder(root) == [1, 2, 4, 3]
    assert inorder(root) == [4, 2, 1, 3]
    assert postorder(root) == [4, 2, 3, 1]
    assert level_order(root) == [[1], [2, 3], [4]]

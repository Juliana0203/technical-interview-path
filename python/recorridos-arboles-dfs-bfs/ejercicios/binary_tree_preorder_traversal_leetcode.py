"""LeetCode 144 - Binary Tree Preorder Traversal (Easy).

DFS iterativo con pila: raíz, izquierda, derecha. Tiempo O(n); espacio O(h).
"""

from __future__ import annotations


class TreeNode:
    def __init__(
        self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None
    ) -> None:
        self.val, self.left, self.right = val, left, right


class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        """Devuelve los valores preorder, sin contar la salida en el espacio."""
        if root is None:
            return []
        stack = [root]
        result: list[int] = []
        while stack:
            node = stack.pop()
            result.append(node.val)
            if node.right is not None:
                stack.append(node.right)
            if node.left is not None:
                stack.append(node.left)
        return result


if __name__ == "__main__":
    assert Solution().preorderTraversal(TreeNode(1, right=TreeNode(2))) == [1, 2]

"""LeetCode 230 - Kth Smallest Element in a BST (Medium).

Inorder iterativo hasta el k-ésimo elemento: tiempo O(h + k),
espacio auxiliar O(h), con altura h y k válido.
"""

from __future__ import annotations


class TreeNode:
    def __init__(
        self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None
    ) -> None:
        """Crea un nodo. Tiempo O(1); espacio O(1)."""
        self.val, self.left, self.right = val, left, right


class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        """Devuelve el k-ésimo menor. Tiempo O(h + k); espacio O(h)."""
        if k <= 0:
            raise ValueError("k debe ser positivo.")
        stack: list[TreeNode] = []
        current = root
        while current is not None or stack:
            while current is not None:
                stack.append(current)
                current = current.left
            current = stack.pop()
            k -= 1
            if k == 0:
                return current.val
            current = current.right
        raise ValueError("k excede la cantidad de nodos.")


if __name__ == "__main__":
    assert Solution().kthSmallest(TreeNode(3, TreeNode(1, right=TreeNode(2))), 2) == 2

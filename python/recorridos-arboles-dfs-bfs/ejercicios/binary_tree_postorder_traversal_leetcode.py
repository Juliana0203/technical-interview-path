"""LeetCode 145 - Binary Tree Postorder Traversal (Easy).

DFS iterativo con nodos marcados. Tiempo O(n); espacio auxiliar O(h).
"""

from __future__ import annotations


class TreeNode:
    def __init__(
        self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None
    ) -> None:
        self.val, self.left, self.right = val, left, right


class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        """Devuelve los valores en orden izquierda, derecha, raíz."""
        if root is None:
            return []
        stack = [(root, False)]
        result: list[int] = []
        while stack:
            node, visited = stack.pop()
            if visited:
                result.append(node.val)
            else:
                stack.append((node, True))
                if node.right is not None:
                    stack.append((node.right, False))
                if node.left is not None:
                    stack.append((node.left, False))
        return result


if __name__ == "__main__":
    assert Solution().postorderTraversal(TreeNode(1, right=TreeNode(2))) == [2, 1]

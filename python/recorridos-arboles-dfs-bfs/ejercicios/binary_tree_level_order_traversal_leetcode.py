"""LeetCode 102 - Binary Tree Level Order Traversal (Medium).

BFS con deque y tamaño por nivel. Tiempo O(n); espacio auxiliar O(w).
"""

from __future__ import annotations

from collections import deque


class TreeNode:
    def __init__(
        self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None
    ) -> None:
        self.val, self.left, self.right = val, left, right


class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        """Devuelve una lista por nivel de izquierda a derecha."""
        if root is None:
            return []
        queue = deque([root])
        result: list[list[int]] = []
        while queue:
            level: list[int] = []
            for _ in range(len(queue)):
                node = queue.popleft()
                level.append(node.val)
                if node.left is not None:
                    queue.append(node.left)
                if node.right is not None:
                    queue.append(node.right)
            result.append(level)
        return result


if __name__ == "__main__":
    assert Solution().levelOrder(TreeNode(1, TreeNode(2), TreeNode(3))) == [[1], [2, 3]]

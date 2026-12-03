"""LeetCode 199 - Binary Tree Right Side View (Medium).

BFS y último nodo de cada nivel. Tiempo O(n); espacio auxiliar O(w).
"""

from __future__ import annotations

from collections import deque


class TreeNode:
    def __init__(
        self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None
    ) -> None:
        self.val, self.left, self.right = val, left, right


class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        """Devuelve los valores visibles desde la derecha de cada nivel."""
        if root is None:
            return []
        queue = deque([root])
        result: list[int] = []
        while queue:
            result.append(queue[-1].val)
            for _ in range(len(queue)):
                node = queue.popleft()
                if node.left is not None:
                    queue.append(node.left)
                if node.right is not None:
                    queue.append(node.right)
        return result


if __name__ == "__main__":
    assert Solution().rightSideView(TreeNode(1, TreeNode(2), TreeNode(3))) == [1, 3]

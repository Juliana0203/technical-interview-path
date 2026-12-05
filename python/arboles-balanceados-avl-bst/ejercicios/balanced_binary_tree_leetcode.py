"""LeetCode 110 - Balanced Binary Tree (Easy).

DFS postorder iterativo: calcula cada altura una vez.
Tiempo O(n); espacio auxiliar O(h).
"""

from __future__ import annotations


class TreeNode:
    def __init__(
        self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None
    ) -> None:
        """Crea un nodo. Tiempo O(1); espacio O(1)."""
        self.val, self.left, self.right = val, left, right


class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        """Comprueba el balance de cada nodo. Tiempo O(n); espacio O(h)."""
        if root is None:
            return True
        stack: list[tuple[TreeNode, int, int]] = [(root, 0, 0)]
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
    assert Solution().isBalanced(TreeNode(1, TreeNode(2), TreeNode(3)))
    assert not Solution().isBalanced(TreeNode(1, TreeNode(2, TreeNode(3))))

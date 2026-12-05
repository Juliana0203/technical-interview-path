"""LeetCode 98 - Validate Binary Search Tree (Medium).

DFS con límites estrictos heredados. Tiempo O(n); espacio auxiliar O(h).
"""

from __future__ import annotations


class TreeNode:
    def __init__(
        self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None
    ) -> None:
        """Crea un nodo. Tiempo O(1); espacio O(1)."""
        self.val, self.left, self.right = val, left, right


class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        """Comprueba límites de todos los ancestros. Tiempo O(n); espacio O(h)."""
        if root is None:
            return True
        stack: list[tuple[TreeNode, int | None, int | None]] = [(root, None, None)]
        while stack:
            node, low, high = stack.pop()
            if (low is not None and node.val <= low) or (
                high is not None and node.val >= high
            ):
                return False
            if node.right is not None:
                stack.append((node.right, node.val, high))
            if node.left is not None:
                stack.append((node.left, low, node.val))
        return True


if __name__ == "__main__":
    assert Solution().isValidBST(TreeNode(2, TreeNode(1), TreeNode(3)))
    assert not Solution().isValidBST(TreeNode(5, TreeNode(1), TreeNode(4)))

"""LeetCode 104 (Easy): DFS iterativo con profundidad.

Tiempo O(n); espacio O(n) en el peor caso.
"""


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode | None" = None,
                 right: "TreeNode | None" = None) -> None:
        self.val, self.left, self.right = val, left, right


class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        """Devuelve la altura en número de nodos."""
        if root is None:
            return 0
        stack = [(root, 1)]
        best = 0
        while stack:
            node, depth = stack.pop()
            best = max(best, depth)
            if node.left is not None:
                stack.append((node.left, depth + 1))
            if node.right is not None:
                stack.append((node.right, depth + 1))
        return best


if __name__ == "__main__":
    assert Solution().maxDepth(TreeNode(1, TreeNode(2))) == 2
    assert Solution().maxDepth(None) == 0

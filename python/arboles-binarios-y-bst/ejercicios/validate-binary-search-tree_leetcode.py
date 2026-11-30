"""LeetCode 98 (Medium): recorrido inorder estrictamente creciente.

Tiempo O(n); espacio O(h) por la pila.
"""


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode | None" = None,
                 right: "TreeNode | None" = None) -> None:
        self.val, self.left, self.right = val, left, right


class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        """Verifica el orden estricto de todos los nodos."""
        stack: list[TreeNode] = []
        previous: int | None = None
        while root is not None or stack:
            while root is not None:
                stack.append(root)
                root = root.left
            root = stack.pop()
            if previous is not None and root.val <= previous:
                return False
            previous = root.val
            root = root.right
        return True


if __name__ == "__main__":
    assert Solution().isValidBST(TreeNode(2, TreeNode(1), TreeNode(3)))
    assert not Solution().isValidBST(TreeNode(5, TreeNode(1), TreeNode(4)))
    assert not Solution().isValidBST(TreeNode(2, TreeNode(2)))

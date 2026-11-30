"""LeetCode 700 (Easy): búsqueda dirigida por el orden del BST.

Tiempo O(h); espacio O(1), con h altura del árbol.
"""


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode | None" = None,
                 right: "TreeNode | None" = None) -> None:
        self.val, self.left, self.right = val, left, right


class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        """Devuelve el nodo encontrado o None."""
        while root is not None and root.val != val:
            root = root.left if val < root.val else root.right
        return root


if __name__ == "__main__":
    root = TreeNode(2, TreeNode(1), TreeNode(3))
    assert Solution().searchBST(root, 1) is root.left
    assert Solution().searchBST(root, 4) is None

"""LeetCode 108 - Convert Sorted Array to Binary Search Tree (Easy).

Divide y vencerás con el elemento central, sin copiar sublistas.
Tiempo O(n); espacio auxiliar O(log n), más O(n) nodos de salida.
"""

from __future__ import annotations


class TreeNode:
    def __init__(
        self, val: int = 0, left: TreeNode | None = None, right: TreeNode | None = None
    ) -> None:
        """Crea un nodo. Tiempo O(1); espacio O(1)."""
        self.val, self.left, self.right = val, left, right


class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        """Construye un BST balanceado desde valores ordenados y únicos.

        Tiempo O(n); espacio auxiliar O(log n), sin contar los nodos de salida.
        """
        def build(left: int, right: int) -> TreeNode | None:
            if left >= right:
                return None
            middle = (left + right) // 2
            node = TreeNode(nums[middle])
            node.left = build(left, middle)
            node.right = build(middle + 1, right)
            return node

        return build(0, len(nums))


if __name__ == "__main__":
    root = Solution().sortedArrayToBST([-10, -3, 0, 5, 9])
    assert root is not None and root.val == 0
    assert Solution().sortedArrayToBST([]) is None

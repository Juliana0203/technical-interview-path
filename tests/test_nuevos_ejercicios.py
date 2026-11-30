import itertools
import runpy
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1] / "python"


def solution(topic, name):
    return runpy.run_path(str(ROOT / topic / "ejercicios" / name))["Solution"]()


class NuevosEjerciciosTests(unittest.TestCase):
    def test_product_except_self_with_zero_and_negative(self):
        algorithm = solution("arrays", "product-of-array-except-self_leetcode.py")
        for nums in itertools.product((-2, 0, 3), repeat=4):
            expected = []
            for index in range(len(nums)):
                product = 1
                for other, value in enumerate(nums):
                    if other != index:
                        product *= value
                expected.append(product)
            self.assertEqual(algorithm.productExceptSelf(list(nums)), expected)

    def test_rotated_binary_search_all_pivots(self):
        algorithm = solution("busqueda-binaria", "search-in-rotated-sorted-array_leetcode.py")
        for size in range(1, 10):
            values = list(range(size))
            for pivot in range(size):
                rotated = values[pivot:] + values[:pivot]
                for target in range(-1, size + 1):
                    expected = rotated.index(target) if target in rotated else -1
                    self.assertEqual(algorithm.search(rotated, target), expected)

    def test_kth_largest_with_duplicates(self):
        algorithm = solution("heaps-y-priority-queues", "kth-largest-element-in-an-array_leetcode.py")
        for nums in itertools.product((-1, 0, 1), repeat=4):
            for k in range(1, len(nums) + 1):
                self.assertEqual(algorithm.findKthLargest(list(nums), k), sorted(nums, reverse=True)[k - 1])

    def test_graph_islands_does_not_merge_diagonals(self):
        algorithm = solution("grafos-representacion-dfs-bfs", "number-of-islands_leetcode.py")
        self.assertEqual(algorithm.numIslands([["1", "0"], ["0", "1"]]), 2)

    def test_bst_validation_checks_ancestor_bounds(self):
        module = runpy.run_path(
            str(ROOT / "arboles-binarios-y-bst" / "ejercicios" / "validate-binary-search-tree_leetcode.py")
        )
        node = module["TreeNode"]
        root = node(5, node(3), node(7, node(4), node(8)))
        self.assertFalse(module["Solution"]().isValidBST(root))

    def test_rpn_division_truncates_towards_zero(self):
        algorithm = solution("pilas-y-colas", "evaluate-reverse-polish-notation_leetcode.py")
        self.assertEqual(algorithm.evalRPN(["7", "-3", "/"]), -2)
        self.assertEqual(algorithm.evalRPN(["-7", "-3", "/"]), 2)
        with self.assertRaises(ZeroDivisionError):
            algorithm.evalRPN(["1", "0", "/"])


if __name__ == "__main__":
    unittest.main()

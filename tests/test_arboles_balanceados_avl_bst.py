import itertools
import random
import runpy
from pathlib import Path

import pytest


TOPIC = Path(__file__).resolve().parents[1] / "python" / "arboles-balanceados-avl-bst"
implementation = runpy.run_path(str(TOPIC / "arboles_balanceados_avl_bst.py"))
AVLTree = implementation["AVLTree"]
Node = implementation["Node"]
exercises = TOPIC / "ejercicios"
balanced = runpy.run_path(str(exercises / "balanced_binary_tree_leetcode.py"))
validate = runpy.run_path(str(exercises / "validate_binary_search_tree_leetcode.py"))
convert = runpy.run_path(
    str(exercises / "convert_sorted_array_to_binary_search_tree_leetcode.py")
)
kth = runpy.run_path(str(exercises / "kth_smallest_element_in_a_bst_leetcode.py"))


def assert_avl_invariants(node, lower=None, upper=None):
    if node is None:
        return 0
    assert lower is None or lower < node.value
    assert upper is None or node.value < upper
    left = assert_avl_invariants(node.left, lower, node.value)
    right = assert_avl_invariants(node.right, node.value, upper)
    assert abs(left - right) <= 1
    assert node.height == 1 + max(left, right)
    return node.height


@pytest.mark.parametrize("values", [(30, 20, 10), (10, 20, 30), (30, 10, 20), (10, 30, 20)])
def test_all_four_rotations(values):
    tree = AVLTree()
    for value in values:
        assert tree.insert(value)
        assert_avl_invariants(tree.root)
    assert tree.root.value == 20
    assert tree.inorder() == [10, 20, 30]
    assert not tree.insert(20)
    assert_avl_invariants(tree.root)


def test_insert_delete_and_contains_against_set():
    rng = random.Random(2026)
    tree = AVLTree()
    expected = set()
    for _ in range(1500):
        value = rng.randrange(-50, 51)
        if rng.randrange(2):
            assert tree.insert(value) == (value not in expected)
            expected.add(value)
        else:
            assert tree.delete(value) == (value in expected)
            expected.discard(value)
        assert tree.inorder() == sorted(expected)
        assert tree.contains(value) == (value in expected)
        assert_avl_invariants(tree.root)
        assert implementation["is_balanced"](tree.root)
        assert implementation["is_valid_bst"](tree.root)
    for value in list(expected):
        assert tree.delete(value)
        assert_avl_invariants(tree.root)
    assert tree.root is None
    assert not tree.delete(0)


def test_delete_root_with_two_children_and_successor_child():
    tree = AVLTree()
    for value in (20, 10, 30, 25, 40, 27):
        tree.insert(value)
    assert tree.delete(20)
    assert tree.inorder() == [10, 25, 27, 30, 40]
    assert_avl_invariants(tree.root)


def test_validators_reject_ancestor_violations_duplicates_and_imbalance():
    assert implementation["is_valid_bst"](None)
    assert implementation["is_balanced"](None)
    root = Node(10)
    root.left = Node(5)
    root.left.right = Node(12)
    assert not implementation["is_valid_bst"](root)
    root.left.right.value = 10
    assert not implementation["is_valid_bst"](root)
    root.left.right.value = 7
    assert implementation["is_valid_bst"](root)
    root.left.left = Node(3)
    root.left.left.left = Node(2)
    assert not implementation["is_balanced"](root)


def test_deep_arbitrary_tree_validators_do_not_recurse():
    root = Node(0)
    current = root
    for value in range(1, 1500):
        current.right = Node(value)
        current = current.right
    assert implementation["is_valid_bst"](root)
    assert not implementation["is_balanced"](root)
    exercise_root = balanced["TreeNode"](0)
    current = exercise_root
    for value in range(1, 1500):
        current.right = balanced["TreeNode"](value)
        current = current.right
    assert not balanced["Solution"]().isBalanced(exercise_root)


def test_balance_matches_recursive_reference_for_arbitrary_shapes():
    def reference(node):
        if node is None:
            return True, 0
        left_valid, left = reference(node.left)
        right_valid, right = reference(node.right)
        return left_valid and right_valid and abs(left - right) <= 1, 1 + max(left, right)

    for flags in itertools.product((False, True), repeat=14):
        nodes = [Node(i) for i in range(15)]
        for i in range(7):
            if flags[2 * i]:
                nodes[i].left = nodes[2 * i + 1]
            if flags[2 * i + 1]:
                nodes[i].right = nodes[2 * i + 2]
        assert implementation["is_balanced"](nodes[0]) == reference(nodes[0])[0]


def test_balanced_and_bst_leetcode_cases():
    balance_node = balanced["TreeNode"]
    balance_solution = balanced["Solution"]()
    assert balance_solution.isBalanced(None)
    assert balance_solution.isBalanced(balance_node(1))
    assert balance_solution.isBalanced(balance_node(1, balance_node(2), balance_node(3)))
    assert not balance_solution.isBalanced(
        balance_node(1, balance_node(2, balance_node(3)))
    )
    bst_node = validate["TreeNode"]
    solution = validate["Solution"]()
    assert solution.isValidBST(None)
    assert solution.isValidBST(bst_node(0, bst_node(-1), bst_node(2**40)))
    assert not solution.isValidBST(bst_node(5, bst_node(3, right=bst_node(6))))
    assert not solution.isValidBST(bst_node(2, bst_node(2)))


def test_sorted_array_to_bst_has_all_values_and_is_balanced():
    solution = convert["Solution"]()

    def inspect(node):
        if node is None:
            return [], 0
        left_values, left_height = inspect(node.left)
        right_values, right_height = inspect(node.right)
        assert abs(left_height - right_height) <= 1
        return left_values + [node.val] + right_values, 1 + max(left_height, right_height)

    for size in range(65):
        values = list(range(-size, size, 2))
        assert inspect(solution.sortedArrayToBST(values))[0] == values


def test_kth_smallest_and_invalid_ranks():
    node = kth["TreeNode"]
    root = node(5, node(3, node(1), node(4)), node(7, node(6), node(9)))
    solution = kth["Solution"]()
    for rank, value in enumerate((1, 3, 4, 5, 6, 7, 9), start=1):
        assert solution.kthSmallest(root, rank) == value
    for root_value, rank in itertools.product((root, None), (0, -1, 8)):
        with pytest.raises(ValueError):
            solution.kthSmallest(root_value, rank)

import runpy
from pathlib import Path


TOPIC = Path(__file__).resolve().parents[1] / "python" / "recorridos-arboles-dfs-bfs"
implementation = runpy.run_path(str(TOPIC / "recorridos_arboles_dfs_bfs.py"))
Node = implementation["TreeNode"]
exercises = TOPIC / "ejercicios"
preorder_module = runpy.run_path(
    str(exercises / "binary_tree_preorder_traversal_leetcode.py")
)
postorder_module = runpy.run_path(
    str(exercises / "binary_tree_postorder_traversal_leetcode.py")
)
level_module = runpy.run_path(
    str(exercises / "binary_tree_level_order_traversal_leetcode.py")
)
right_module = runpy.run_path(
    str(exercises / "binary_tree_right_side_view_leetcode.py")
)


def test_traversals_empty_single_and_asymmetric_tree():
    for name in ("preorder", "inorder", "postorder", "level_order"):
        assert implementation[name](None) == []
    root = Node(1, Node(2, None, Node(4)), Node(3, Node(5), None))
    assert implementation["preorder"](root) == [1, 2, 4, 3, 5]
    assert implementation["inorder"](root) == [2, 4, 1, 5, 3]
    assert implementation["postorder"](root) == [4, 2, 5, 3, 1]
    assert implementation["level_order"](root) == [[1], [2, 3], [4, 5]]
    for name in ("preorder", "inorder", "postorder"):
        assert implementation[name](Node(-1)) == [-1]
    assert implementation["level_order"](Node(-1)) == [[-1]]


def test_traversals_handle_deep_trees_without_recursion():
    root = Node(0)
    current = root
    for value in range(1, 1500):
        current.left = Node(value)
        current = current.left
    ascending = list(range(1500))
    assert implementation["preorder"](root) == ascending
    assert implementation["inorder"](root) == ascending[::-1]
    assert implementation["postorder"](root) == ascending[::-1]
    assert implementation["level_order"](root) == [[value] for value in ascending]


def test_exercises_on_asymmetric_trees_and_empty_inputs():
    for module, method in (
        (preorder_module, "preorderTraversal"),
        (postorder_module, "postorderTraversal"),
        (level_module, "levelOrder"),
        (right_module, "rightSideView"),
    ):
        solution = module["Solution"]()
        tree_node = module["TreeNode"]
        root = tree_node(1, tree_node(2, None, tree_node(5)), tree_node(3))
        assert getattr(solution, method)(None) == []
        expected = {
            "preorderTraversal": [1, 2, 5, 3],
            "postorderTraversal": [5, 2, 3, 1],
            "levelOrder": [[1], [2, 3], [5]],
            "rightSideView": [1, 3, 5],
        }
        assert getattr(solution, method)(root) == expected[method]
        assert getattr(solution, method)(tree_node(0)) == (
            [[0]] if method == "levelOrder" else [0]
        )


def test_leetcode_dfs_handles_deep_right_chain():
    for module, method in (
        (preorder_module, "preorderTraversal"),
        (postorder_module, "postorderTraversal"),
    ):
        node_type = module["TreeNode"]
        root = node_type(0)
        current = root
        for value in range(1, 1500):
            current.right = node_type(value)
            current = current.right
        expected = list(range(1500))
        if method == "postorderTraversal":
            expected.reverse()
        assert getattr(module["Solution"](), method)(root) == expected

"""Casos borde de las estructuras y algoritmos restantes."""

from pathlib import Path

import pytest


def test_set_empty_duplicates_collisions_and_growth(load_module):
    values = load_module("conjuntos")["IntSet"]()
    assert len(values) == 0 and 0 not in values
    with pytest.raises(KeyError):
        values.remove(0)
    for value in (0, 8, 16, -8, 2**80):
        assert values.add(value)
    assert not values.add(8)
    values.remove(8)
    assert 8 not in values and 16 in values and len(values) == 4
    for value in range(100):
        values.add(value)
    assert all(value in values for value in range(100))


def test_bst_removes_root_with_zero_one_and_two_children(load_module):
    tree = load_module("arboles-binarios-y-bst")["BinarySearchTree"]()
    assert tree.inorder() == [] and not tree.remove(0)
    assert tree.insert(0) and not tree.insert(0)
    assert tree.remove(0) and tree.inorder() == []
    for value in (5, 3, 7, 6, 8, -1):
        assert tree.insert(value)
    assert tree.remove(5)
    assert tree.inorder() == [-1, 3, 6, 7, 8]
    assert tree.remove(3)
    assert tree.inorder() == [-1, 6, 7, 8]
    assert tree.contains(-1) and not tree.contains(5)


def test_heap_duplicates_single_and_empty(load_module):
    heap_class = load_module("heaps-y-priority-queues")["MinHeap"]
    values = [5, -1, 5, 0]
    heap = heap_class(values)
    assert values == [5, -1, 5, 0]
    assert heap.peek() == -1
    heap.push(-2)
    assert [heap.pop() for _ in range(5)] == [-2, -1, 0, 5, 5]
    assert len(heap) == 0
    with pytest.raises(IndexError):
        heap.peek()
    with pytest.raises(IndexError):
        heap.pop()
    heap.push(7)
    assert heap.pop() == 7


def test_graph_reachable_levels_matrix_and_missing_start(load_module):
    graph = load_module("grafos-representacion-dfs-bfs")["Graph"]()
    graph.add_edge("a", "b")
    graph.add_edge("a", "c")
    graph.add_edge("b", "d")
    graph.add_edge("c", "d")
    graph.add_edge("a", "a")
    graph.add_vertex("isolated")
    bfs = graph.bfs("a")
    assert bfs[0] == "a" and set(bfs[1:3]) == {"b", "c"} and bfs[-1] == "d"
    assert set(graph.dfs("a")) == {"a", "b", "c", "d"}
    assert graph.bfs("isolated") == ["isolated"]
    vertices, matrix = graph.adjacency_matrix()
    a, b = vertices.index("a"), vertices.index("b")
    assert matrix[a][a] == 1 and matrix[a][b] == matrix[b][a] == 1
    with pytest.raises(KeyError):
        graph.bfs("missing")
    with pytest.raises(KeyError):
        graph.dfs("missing")


def test_two_pointer_algorithms_edge_cases(load_module):
    algorithms = load_module("two-pointers-y-sliding-window")
    values = [0]
    algorithms["reverse_in_place"](values)
    assert values == [0]
    assert algorithms["find_pair_sorted"]([], 0) is None
    assert algorithms["find_pair_sorted"]([-1, -1], -2) == (0, 1)
    with pytest.raises(ValueError):
        algorithms["find_pair_sorted"]([2, 1], 3)
    assert algorithms["max_fixed_window_sum"]([-3, -2, -1], 2) == -3
    with pytest.raises(ValueError):
        algorithms["max_fixed_window_sum"]([], 1)
    assert algorithms["min_subarray_length"]([], 1) == 0
    with pytest.raises(ValueError):
        algorithms["min_subarray_length"]([1, -1], 2)
    assert algorithms["longest_unique_substring_length"]("") == 0
    assert algorithms["longest_unique_substring_length"]("abba") == 2


@pytest.mark.parametrize(
    ("topic", "filename", "key", "expected"),
    [
        ("arrays", "listas.py", "mi_lista", [99, 20, 30]),
        ("conjuntos", "conjuntos.py", "unicos", {1, 2, 3, 4}),
        ("grafos-representacion-dfs-bfs", "grafos.py", "grafo", {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D"], "D": ["B", "C"]}),
        ("heaps-y-priority-queues", "heaps.py", "menor", 0),
    ],
)
def test_examples_execute_and_preserve_expected_results(load_module, topic, filename, key, expected):
    example = load_module(topic, Path("ejemplos") / filename)
    assert example[key] == expected


def test_tree_and_linked_list_examples(load_module):
    tree = load_module("arboles-binarios-y-bst", Path("ejemplos") / "arboles-binarios.py")
    assert tree["raiz"].izq.valor == 5 and tree["raiz"].der.valor == 15
    linked = load_module("listas-enlazadas", Path("ejemplos") / "listas-enlazadas.py")
    assert linked["cabeza"].siguiente.siguiente.valor == 30

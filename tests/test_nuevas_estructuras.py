import random
import runpy
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1] / "python"


def load(topic, symbol):
    return runpy.run_path(str(ROOT / topic / f"{topic}.py"))[symbol]


IntSet = load("conjuntos", "IntSet")
BST = load("arboles-binarios-y-bst", "BinarySearchTree")
MinHeap = load("heaps-y-priority-queues", "MinHeap")
Graph = load("grafos-representacion-dfs-bfs", "Graph")


class NuevasEstructurasTests(unittest.TestCase):
    def test_set_resize_duplicates_and_missing(self):
        actual = IntSet()
        values = list(range(-20, 40)) + [0, 8, 8]
        for value in values:
            actual.add(value)
        expected = set(values)
        self.assertEqual(len(actual), len(expected))
        for value in expected:
            self.assertIn(value, actual)
        for value in range(-20, 20):
            actual.remove(value)
            expected.remove(value)
        self.assertEqual(len(actual), len(expected))
        with self.assertRaises(KeyError):
            actual.remove(-20)

    def test_bst_against_set_during_insertion_and_removal(self):
        rng = random.Random(42)
        tree = BST()
        expected = set()
        for _ in range(300):
            value = rng.randrange(50)
            if rng.randrange(2):
                result = tree.insert(value)
                self.assertEqual(result, value not in expected)
                expected.add(value)
            else:
                result = tree.remove(value)
                self.assertEqual(result, value in expected)
                expected.discard(value)
            self.assertEqual(tree.inorder(), sorted(expected))
            self.assertEqual(tree.contains(value), value in expected)

    def test_heap_matches_sorted_values(self):
        rng = random.Random(7)
        values = [rng.randrange(-30, 30) for _ in range(100)]
        heap = MinHeap(values[:50])
        for value in values[50:]:
            heap.push(value)
        self.assertEqual([heap.pop() for _ in values], sorted(values))
        with self.assertRaises(IndexError):
            heap.peek()
        with self.assertRaises(IndexError):
            heap.pop()

    def test_graph_cycle_disconnected_and_matrix(self):
        graph = Graph()
        for a, b in (("A", "B"), ("B", "C"), ("C", "A"), ("C", "C")):
            graph.add_edge(a, b)
        graph.add_vertex("D")
        for traversal in (graph.bfs, graph.dfs):
            self.assertEqual(set(traversal("A")), {"A", "B", "C"})
            self.assertEqual(traversal("D"), ["D"])
            with self.assertRaises(KeyError):
                traversal("missing")
        vertices, matrix = graph.adjacency_matrix()
        self.assertEqual(matrix[vertices.index("A")][vertices.index("B")], 1)
        self.assertEqual(matrix[vertices.index("B")][vertices.index("A")], 1)
        self.assertEqual(matrix[vertices.index("C")][vertices.index("C")], 1)
        self.assertEqual(matrix[vertices.index("A")][vertices.index("D")], 0)


if __name__ == "__main__":
    unittest.main()

"""Grafo no dirigido con lista de adyacencia y recorridos BFS y DFS."""

from collections import deque
from collections.abc import Iterator


class Graph:
    def __init__(self) -> None:
        """Crea un grafo vacío. Tiempo y espacio: O(1)."""
        self._neighbors: dict[str, set[str]] = {}

    def add_vertex(self, vertex: str) -> None:
        """Añade un vértice. Tiempo esperado O(1), espacio adicional O(1)."""
        self._neighbors.setdefault(vertex, set())

    def add_edge(self, first: str, second: str) -> None:
        """Añade una arista. Tiempo esperado amortizado O(1), espacio adicional O(1)."""
        self.add_vertex(first)
        self.add_vertex(second)
        self._neighbors[first].add(second)
        self._neighbors[second].add(first)

    def adjacency_matrix(self) -> tuple[list[str], list[list[int]]]:
        """Devuelve vértices y matriz. Tiempo esperado y espacio O(V² + E)."""
        vertices = list(self._neighbors)
        positions = {vertex: index for index, vertex in enumerate(vertices)}
        matrix = [[0] * len(vertices) for _ in vertices]
        for vertex, neighbors in self._neighbors.items():
            for neighbor in neighbors:
                matrix[positions[vertex]][positions[neighbor]] = 1
        return vertices, matrix

    def bfs(self, start: str) -> list[str]:
        """Recorre en amplitud. Tiempo esperado O(V+E), espacio O(V)."""
        if start not in self._neighbors:
            raise KeyError(start)
        visited = {start}
        queue = deque([start])
        result: list[str] = []
        while queue:
            vertex = queue.popleft()
            result.append(vertex)
            for neighbor in self._neighbors[vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return result

    def dfs(self, start: str) -> list[str]:
        """Recorre en profundidad. Tiempo esperado O(V+E), espacio O(V)."""
        if start not in self._neighbors:
            raise KeyError(start)
        visited = {start}
        stack: list[Iterator[str]] = [iter(self._neighbors[start])]
        result = [start]
        while stack:
            neighbor = next(stack[-1], None)
            if neighbor is None:
                stack.pop()
            elif neighbor not in visited:
                visited.add(neighbor)
                result.append(neighbor)
                stack.append(iter(self._neighbors[neighbor]))
        return result


if __name__ == "__main__":
    graph = Graph()
    graph.add_edge("A", "B")
    graph.add_edge("B", "C")
    graph.add_vertex("D")
    assert graph.bfs("A")[0] == "A"
    assert set(graph.dfs("A")) == {"A", "B", "C"}
    assert graph.bfs("D") == ["D"]
    vertices, matrix = graph.adjacency_matrix()
    assert matrix[vertices.index("A")][vertices.index("B")] == 1
    try:
        graph.dfs("missing")
    except KeyError:
        pass
    else:
        raise AssertionError("Se esperaba KeyError")
    print("Grafo: OK")

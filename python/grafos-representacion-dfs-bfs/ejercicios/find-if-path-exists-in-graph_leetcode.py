"""LeetCode 1971 (Easy): BFS en lista de adyacencia.

Tiempo O(V+E); espacio O(V+E).
"""

from collections import deque


class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        """Comprueba si existe un camino no dirigido."""
        neighbors: list[list[int]] = [[] for _ in range(n)]
        for first, second in edges:
            neighbors[first].append(second)
            neighbors[second].append(first)
        visited = [False] * n
        visited[source] = True
        queue = deque([source])
        while queue:
            node = queue.popleft()
            if node == destination:
                return True
            for neighbor in neighbors[node]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(neighbor)
        return False


if __name__ == "__main__":
    assert Solution().validPath(3, [[0, 1], [1, 2]], 0, 2)
    assert not Solution().validPath(3, [[0, 1]], 0, 2)

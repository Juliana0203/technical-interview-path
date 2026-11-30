"""LeetCode 733 (Easy): BFS sobre píxeles conectados.

Tiempo O(m*n); espacio O(m*n) para la cola.
"""

from collections import deque


class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        """Colorea la componente y modifica la matriz original."""
        original = image[sr][sc]
        if original == color:
            return image
        rows, cols = len(image), len(image[0])
        image[sr][sc] = color
        queue = deque([(sr, sc)])
        while queue:
            row, col = queue.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                r, c = row + dr, col + dc
                if 0 <= r < rows and 0 <= c < cols and image[r][c] == original:
                    image[r][c] = color
                    queue.append((r, c))
        return image


if __name__ == "__main__":
    assert Solution().floodFill([[1, 1], [1, 0]], 0, 0, 2) == [[2, 2], [2, 0]]
    assert Solution().floodFill([[0]], 0, 0, 0) == [[0]]

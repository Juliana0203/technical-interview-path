"""LeetCode 200 (Medium): DFS iterativo de componentes.

Tiempo O(m*n); espacio O(m*n) por la pila. Modifica grid.
"""


class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        """Cuenta componentes de celdas de tierra ortogonales."""
        if not grid or not grid[0]:
            return 0
        rows, cols = len(grid), len(grid[0])
        count = 0
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] != "1":
                    continue
                count += 1
                grid[row][col] = "0"
                stack = [(row, col)]
                while stack:
                    r, c = stack.pop()
                    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1":
                            grid[nr][nc] = "0"
                            stack.append((nr, nc))
        return count


if __name__ == "__main__":
    assert Solution().numIslands([["1", "1", "0"], ["0", "0", "1"]]) == 2
    assert Solution().numIslands([]) == 0

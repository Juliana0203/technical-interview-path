"""LeetCode 304 - Range Sum Query 2D - Immutable (Medium).

Patrón: matriz de sumas prefijas e inclusión-exclusión.
Inicialización: O(rows * cols); consulta: O(1); espacio: O(rows * cols).
"""


class NumMatrix:
    def __init__(self, matrix: list[list[int]]) -> None:
        columns = len(matrix[0]) if matrix else 0
        if any(len(row) != columns for row in matrix):
            raise ValueError("La matriz debe ser rectangular.")
        self.prefix = [[0] * (columns + 1) for _ in range(len(matrix) + 1)]
        for row in range(len(matrix)):
            for column in range(columns):
                self.prefix[row + 1][column + 1] = (
                    matrix[row][column]
                    + self.prefix[row][column + 1]
                    + self.prefix[row + 1][column]
                    - self.prefix[row][column]
                )

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        """Devuelve la suma inclusiva del rectángulo en O(1)."""
        rows = len(self.prefix) - 1
        columns = len(self.prefix[0]) - 1
        if row1 > row2 or col1 > col2:
            raise ValueError("Los límites del rectángulo están invertidos.")
        if (
            row1 < 0
            or col1 < 0
            or row2 >= rows
            or col2 >= columns
        ):
            raise IndexError("El rectángulo está fuera de los límites.")
        return (
            self.prefix[row2 + 1][col2 + 1]
            - self.prefix[row1][col2 + 1]
            - self.prefix[row2 + 1][col1]
            + self.prefix[row1][col1]
        )


if __name__ == "__main__":
    matrix = NumMatrix(
        [
            [3, 0, 1, 4, 2],
            [5, 6, 3, 2, 1],
            [1, 2, 0, 1, 5],
            [4, 1, 0, 1, 7],
            [1, 0, 3, 0, 5],
        ]
    )
    assert matrix.sumRegion(2, 1, 4, 3) == 8
    assert matrix.sumRegion(1, 1, 2, 2) == 11
    assert matrix.sumRegion(1, 2, 2, 4) == 12
    print("LeetCode 304: OK")

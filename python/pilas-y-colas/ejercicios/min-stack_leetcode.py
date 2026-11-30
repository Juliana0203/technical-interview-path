"""LeetCode 155 (Medium): pila con mínimo acumulado por elemento.

Cada operación tarda O(1) amortizado; espacio O(n).
"""


class MinStack:
    def __init__(self) -> None:
        self.items: list[tuple[int, int]] = []

    def push(self, val: int) -> None:
        """Guarda el valor y el mínimo hasta él."""
        minimum = min(val, self.items[-1][1]) if self.items else val
        self.items.append((val, minimum))

    def pop(self) -> None:
        """Elimina la cima; IndexError si está vacía."""
        self.items.pop()

    def top(self) -> int:
        """Devuelve la cima; IndexError si está vacía."""
        return self.items[-1][0]

    def getMin(self) -> int:
        """Devuelve el mínimo; IndexError si está vacía."""
        return self.items[-1][1]


if __name__ == "__main__":
    stack = MinStack()
    for value in (-2, 0, -3):
        stack.push(value)
    assert stack.getMin() == -3
    stack.pop()
    assert stack.top() == 0 and stack.getMin() == -2

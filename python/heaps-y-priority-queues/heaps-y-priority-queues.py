"""Min-heap binario de enteros implementado con una lista."""


class MinHeap:
    def __init__(self, values: list[int] | None = None) -> None:
        """Construye el heap. Tiempo O(n), espacio O(n) por la copia."""
        self._items = list(values) if values is not None else []
        for index in range(len(self._items) // 2 - 1, -1, -1):
            self._sift_down(index)

    def __len__(self) -> int:
        """Devuelve la cantidad. Tiempo y espacio O(1)."""
        return len(self._items)

    def peek(self) -> int:
        """Consulta el mínimo; falla si está vacío. Tiempo y espacio O(1)."""
        if not self._items:
            raise IndexError("El heap está vacío")
        return self._items[0]

    def push(self, value: int) -> None:
        """Inserta y asciende. O(log n) amortizado, O(n) peor; espacio O(1) salvo resize."""
        self._items.append(value)
        index = len(self._items) - 1
        while index:
            parent = (index - 1) // 2
            if self._items[parent] <= self._items[index]:
                break
            self._items[parent], self._items[index] = self._items[index], self._items[parent]
            index = parent

    def pop(self) -> int:
        """Extrae el mínimo. O(log n) amortizado, O(n) peor; espacio O(1) salvo resize."""
        minimum = self.peek()
        last = self._items.pop()
        if self._items:
            self._items[0] = last
            self._sift_down(0)
        return minimum

    def _sift_down(self, index: int) -> None:
        """Restaura el orden desde index. Tiempo O(log n), espacio O(1)."""
        size = len(self._items)
        while 2 * index + 1 < size:
            child = 2 * index + 1
            if child + 1 < size and self._items[child + 1] < self._items[child]:
                child += 1
            if self._items[index] <= self._items[child]:
                break
            self._items[index], self._items[child] = self._items[child], self._items[index]
            index = child


if __name__ == "__main__":
    heap = MinHeap([5, 1, 3, 1])
    heap.push(0)
    assert [heap.pop() for _ in range(5)] == [0, 1, 1, 3, 5]
    try:
        heap.pop()
    except IndexError:
        pass
    else:
        raise AssertionError("Se esperaba IndexError")
    print("Min-heap: OK")

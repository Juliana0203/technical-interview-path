"""Conjunto de enteros mediante tabla hash con encadenamiento."""


class IntSet:
    def __init__(self) -> None:
        """Crea un conjunto vacío. Tiempo y espacio: O(1)."""
        self._buckets: list[list[int]] = [[] for _ in range(8)]
        self._size = 0

    def __len__(self) -> int:
        """Devuelve el tamaño. Tiempo y espacio: O(1)."""
        return self._size

    def __contains__(self, value: int) -> bool:
        """Busca un valor. Tiempo esperado O(1), peor O(n); espacio O(1)."""
        return value in self._buckets[hash(value) % len(self._buckets)]

    def add(self, value: int) -> bool:
        """Añade: tiempo esperado amortizado O(1), peor O(n); espacio O(n) al crecer."""
        if value in self:
            return False
        if (self._size + 1) * 4 > len(self._buckets) * 3:
            self._resize()
        self._buckets[hash(value) % len(self._buckets)].append(value)
        self._size += 1
        return True

    def remove(self, value: int) -> None:
        """Elimina o lanza KeyError. Tiempo esperado O(1), peor O(n); espacio O(1)."""
        bucket = self._buckets[hash(value) % len(self._buckets)]
        for index, existing in enumerate(bucket):
            if existing == value:
                bucket.pop(index)
                self._size -= 1
                return
        raise KeyError(value)

    def _resize(self) -> None:
        """Duplica las celdas. Tiempo y espacio: O(n + capacidad)."""
        old = self._buckets
        self._buckets = [[] for _ in range(2 * len(old))]
        for bucket in old:
            for value in bucket:
                self._buckets[hash(value) % len(self._buckets)].append(value)


if __name__ == "__main__":
    values = IntSet()
    assert values.add(8) and values.add(16)
    assert not values.add(8) and len(values) == 2
    assert 8 in values
    values.remove(8)
    assert 8 not in values
    try:
        values.remove(8)
    except KeyError:
        pass
    else:
        raise AssertionError("Se esperaba KeyError")
    print("Conjunto: OK")

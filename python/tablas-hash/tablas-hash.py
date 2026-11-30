from collections.abc import Hashable


class Node:
  def __init__(self, key: Hashable, value: object) -> None:
    """Crea un nodo. Tiempo y espacio: O(1)."""
    self.key = key
    self.value = value
    self.next: Node | None = None


class HashTable:

  def __init__(self, capacity: int = 8) -> None:
    """Crea una tabla vacía. Tiempo y espacio: O(capacity)."""
    if capacity <= 0:
      raise ValueError("La capacidad debe ser positiva")
    self.capacity = capacity
    self.buckets: list[Node | None] = [None] * capacity
    self.size = 0

  def _hash(self, key: Hashable) -> int:
    """Calcula el índice; tiempo y espacio O(1), si hash tiene costo constante."""
    return hash(key) % self.capacity

  def put(self, key: Hashable, value: object) -> None:
    """Inserta o actualiza: O(1) amortizado promedio, O(n) peor; espacio O(n) al crecer."""
    index = self._hash(key)

    current = self.buckets[index]
    while current:
      if current.key == key:
        current.value = value
        return
      current = current.next

    if (self.size + 1) * 4 > self.capacity * 3:
      self._resize()
      index = self._hash(key)
    node = Node(key, value)
    node.next = self.buckets[index]
    self.buckets[index] = node
    self.size += 1

  def _resize(self) -> None:
    """Duplica capacidad y redistribuye nodos. Tiempo y espacio: O(n + capacity)."""
    old_buckets = self.buckets
    self.capacity *= 2
    self.buckets = [None] * self.capacity
    for head in old_buckets:
      current = head
      while current:
        following = current.next
        index = self._hash(current.key)
        current.next = self.buckets[index]
        self.buckets[index] = current
        current = following

  def get(self, key: Hashable) -> object:
    """Obtiene un valor: O(1) promedio, O(n) peor; espacio O(1)."""
    index = self._hash(key)
    current = self.buckets[index]

    while current:
      if current.key == key:
        return current.value
      current = current.next

    raise KeyError(f"La clave '{key}' no existe en la tabla hash.")

  def remove(self, key: Hashable) -> object:
    """Elimina una clave: O(1) promedio, O(n) peor; espacio O(1)."""
    index = self._hash(key)
    current = self.buckets[index]
    prev = None

    while current:
      if current.key == key:
        if prev is None:
          self.buckets[index] = current.next  # Era el primer nodo
        else:
          prev.next = current.next  # Saltamos el nodo a eliminar
        self.size -= 1
        return current.value
      prev = current
      current = current.next

    raise KeyError(f"La clave '{key}' no existe para eliminar.")


# --- Pruebas de funcionamiento local ---
if __name__ == "__main__":
  tabla = HashTable(capacity=5)
  tabla.put("Ana", 25)
  tabla.put("Carlos", 30)
  tabla.put("Lucia", 22)

  print(f"Edad de Ana: {tabla.get('Ana')}")  # 25
  tabla.put("Ana", 26)  # Actualiza el valor
  print(f"Edad actualizada de Ana: {tabla.get('Ana')}")  # 26

  tabla.remove("Carlos")
  print("Carlos eliminado exitosamente.")
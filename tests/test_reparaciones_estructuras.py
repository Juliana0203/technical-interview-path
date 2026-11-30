import runpy
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1] / "python"
DynamicArray = runpy.run_path(str(ROOT / "arrays" / "arrays.py"))["DynamicArray"]
LinkedList = runpy.run_path(str(ROOT / "listas-enlazadas" / "listas-enlazadas.py"))["LinkedList"]
HashTable = runpy.run_path(str(ROOT / "tablas-hash" / "tablas-hash.py"))["HashTable"]


class CollisionKey:
    def __init__(self, value):
        self.value = value

    def __hash__(self):
        return 1

    def __eq__(self, other):
        return isinstance(other, CollisionKey) and self.value == other.value


class ReparacionesEstructurasTests(unittest.TestCase):
    def test_array_zero_capacity_can_grow(self):
        array = DynamicArray(0)
        array.append(5)
        array.append(7)
        self.assertEqual([array.get(0), array.get(1)], [5, 7])
        with self.assertRaises(ValueError):
            DynamicArray(-1)

    def test_negative_erase_does_not_change_list(self):
        linked = LinkedList()
        for value in (10, 20, 30):
            linked.push_back(value)
        with self.assertRaises(IndexError):
            linked.erase(-1)
        self.assertEqual([linked.value_at(i) for i in range(3)], [10, 20, 30])
        self.assertEqual(linked.erase(1), 20)
        with self.assertRaises(IndexError):
            linked.erase(4)

    def test_hash_collisions_updates_resize_and_removal(self):
        table = HashTable(1)
        keys = [CollisionKey(i) for i in range(10)]
        for i, key in enumerate(keys):
            table.put(key, i)
        self.assertEqual(table.size, 10)
        self.assertGreater(table.capacity, 1)
        table.put(CollisionKey(4), 40)
        self.assertEqual(table.size, 10)
        self.assertEqual(table.get(keys[4]), 40)
        self.assertEqual(table.remove(keys[4]), 40)
        self.assertEqual(table.get(keys[5]), 5)
        self.assertEqual(table.size, 9)
        with self.assertRaises(KeyError):
            table.get(keys[4])
        with self.assertRaises(KeyError):
            table.remove(keys[4])
        with self.assertRaises(ValueError):
            HashTable(0)


if __name__ == "__main__":
    unittest.main()

"""Casos de uso y límites de las estructuras educativas."""

import pytest


def test_dynamic_array_validates_indices_and_preserves_values(load_module):
    array = load_module("arrays")["DynamicArray"](0)
    assert array.is_empty()
    for operation in (array.get, array.remove):
        with pytest.raises(IndexError):
            operation(0)
    with pytest.raises(IndexError):
        array.set(-1, 0)
    for value in (0, -1, -1, 10**12):
        array.append(value)
    array.set(0, 7)
    assert [array.get(i) for i in range(len(array))] == [7, -1, -1, 10**12]
    assert array.remove(1) == -1
    assert [array.get(i) for i in range(len(array))] == [7, -1, 10**12]
    with pytest.raises(IndexError):
        array.get(len(array))


def test_linked_list_operations_and_boundaries(load_module):
    linked = load_module("listas-enlazadas")["LinkedList"]()
    assert linked.empty() and linked.size() == 0
    for operation in (linked.pop_front, linked.pop_back, linked.front, linked.back):
        with pytest.raises(IndexError):
            operation()
    with pytest.raises(IndexError):
        linked.value_at(0)
    linked.push_front(0)
    linked.push_back(-1)
    linked.insert(1, -1)
    assert linked.size() == 3 and linked.front() == 0 and linked.back() == -1
    assert [linked.value_at(i) for i in range(3)] == [0, -1, -1]
    assert linked.value_n_from_end(0) == -1
    assert linked.value_n_from_end(2) == 0
    for index in (-1, 3):
        with pytest.raises(IndexError):
            linked.value_n_from_end(index)
    with pytest.raises(IndexError):
        linked.insert(4, 10)
    assert linked.erase(1) == -1
    assert linked.remove_value(-1)
    assert not linked.remove_value(999)
    linked.reverse()
    assert linked.pop_back() == 0
    assert linked.empty()


@pytest.mark.parametrize(
    ("name", "insert", "remove", "peek", "expected"),
    [
        ("Stack", "push", "pop", "peek", [0, -1, 1]),
        ("Queue", "enqueue", "dequeue", "front", [1, -1, 0]),
    ],
)
def test_stack_and_queue(load_module, name, insert, remove, peek, expected):
    structure = load_module("pilas-y-colas")[name]()
    for operation in (remove, peek):
        with pytest.raises(IndexError):
            getattr(structure, operation)()
    for value in (1, -1, 0):
        getattr(structure, insert)(value)
    assert structure.size() == 3 and not structure.is_empty()
    assert getattr(structure, peek)() == expected[0]
    assert [getattr(structure, remove)() for _ in range(3)] == expected
    assert structure.is_empty()


def test_hash_table_collision_removal_and_missing(load_module):
    table = load_module("tablas-hash")["HashTable"](2)
    for key in (0, 2, 4):
        table.put(key, key * 10)
    table.put(2, -1)
    assert table.size == 3 and table.get(2) == -1
    assert table.remove(2) == -1 and table.get(4) == 40
    with pytest.raises(KeyError):
        table.get(2)
    with pytest.raises(KeyError):
        table.remove(2)
    with pytest.raises(TypeError):
        table.put([], 1)


@pytest.mark.parametrize("function", ["binary_search_iterative", "binary_search_recursive"])
@pytest.mark.parametrize(
    ("values", "target", "expected"),
    [([], 1, -1), ([0], 0, 0), ([-5, 0, 8], -5, 0), ([-5, 0, 8], 7, -1)],
)
def test_binary_search_variants(load_module, function, values, target, expected):
    assert load_module("busqueda-binaria")[function](values, target) == expected


@pytest.mark.parametrize("index", [0, 1, 63, 130])
@pytest.mark.parametrize("value", [0, -1, 5, -(2**80)])
def test_bit_operations_match_python(load_module, index, value):
    bits = load_module("manipulacion-de-bits")
    mask = 1 << index
    assert bits["get_bit"](value, index) == ((value >> index) & 1)
    assert bits["set_bit"](value, index) == value | mask
    assert bits["clear_bit"](value, index) == value & ~mask
    assert bits["toggle_bit"](value, index) == value ^ mask


def test_bits_reject_invalid_values_and_handle_large_widths(load_module):
    bits = load_module("manipulacion-de-bits")
    for name in ("get_bit", "set_bit", "clear_bit", "toggle_bit"):
        with pytest.raises(ValueError):
            bits[name](1, -1)
        with pytest.raises(TypeError):
            bits[name](1, 1.5)
    assert bits["count_set_bits"](2**130 - 1) == 130
    assert bits["count_set_bits"](0) == 0
    assert bits["is_power_of_two"](2**130)
    assert not bits["is_power_of_two"](0)
    assert not bits["is_power_of_two"](-2)
    assert bits["to_unsigned"](-1, 64) == 2**64 - 1
    assert bits["reverse_bits"](1, 64) == 2**63
    for name, args in (
        ("count_set_bits", (-1,)),
        ("to_unsigned", (1, 0)),
        ("reverse_bits", (-1, 8)),
        ("reverse_bits", (256, 8)),
    ):
        with pytest.raises(ValueError):
            bits[name](*args)

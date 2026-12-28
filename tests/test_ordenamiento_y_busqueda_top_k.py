import itertools
import runpy
from collections import Counter
from pathlib import Path
from unittest.mock import patch

import pytest


TOPIC = Path(__file__).resolve().parents[1] / "python" / "ordenamiento-y-busqueda-top-k"
implementation = runpy.run_path(str(TOPIC / "ordenamiento_y_busqueda_top_k.py"))
exercises = TOPIC / "ejercicios"
array_solution = runpy.run_path(
    str(exercises / "kth_largest_element_in_an_array_leetcode.py")
)["Solution"]()
frequency_solution = runpy.run_path(
    str(exercises / "top_k_frequent_elements_leetcode.py")
)["Solution"]()
closest_solution = runpy.run_path(
    str(exercises / "k_closest_points_to_origin_leetcode.py")
)["Solution"]()
KthLargest = runpy.run_path(
    str(exercises / "kth_largest_element_in_a_stream_leetcode.py")
)["KthLargest"]


def test_quickselect_and_top_k_against_sorted_reference():
    for size in range(1, 7):
        for values in itertools.product((-2, 0, 3), repeat=size):
            data = list(values)
            ordered = sorted(values)
            for k in range(1, size + 1):
                assert implementation["kth_smallest"](data, k) == ordered[k - 1]
                assert implementation["kth_largest"](data, k) == ordered[-k]
                assert array_solution.findKthLargest(data, k) == ordered[-k]
                assert implementation["top_k_largest"](data, k) == ordered[::-1][:k]
            assert implementation["top_k_largest"](data, 0) == []
            assert data == list(values)


def test_quickselect_adversarial_pivots_and_repeated_values():
    select = implementation["kth_smallest"]
    with patch.dict(implementation["_select"].__globals__, {"randrange": lambda a, b: a}):
        data = list(range(600))
        assert select(data, 600) == 599
        assert select([5] * 5000, 2500) == 5


def test_invalid_ranks_and_empty_inputs():
    for values, k in (([], 1), ([1], 0), ([1], 2), ([1], -1)):
        for name in ("kth_smallest", "kth_largest"):
            with pytest.raises(ValueError):
                implementation[name](values, k)
        with pytest.raises(ValueError):
            array_solution.findKthLargest(values, k)
    assert implementation["top_k_largest"]([], 0) == []
    for values, k in (([], 1), ([1], -1), ([1], 2)):
        with pytest.raises(ValueError):
            implementation["top_k_largest"](values, k)


def test_top_frequent_with_ties_and_invalid_k():
    for size in range(1, 7):
        for values in itertools.product((-1, 0, 1), repeat=size):
            counts = Counter(values)
            for k in range(1, len(counts) + 1):
                result = frequency_solution.topKFrequent(list(values), k)
                assert len(result) == len(set(result)) == k
                assert all(value in counts for value in result)
                assert min(counts[value] for value in result) >= max(
                    (count for value, count in counts.items() if value not in result),
                    default=0,
                )
    for values, k in (([], 1), ([1], 0), ([1, 1], 2)):
        with pytest.raises(ValueError):
            frequency_solution.topKFrequent(values, k)


def test_closest_points_ties_and_invalid_inputs():
    points = [[-1, 0], [1, 0], [0, -2], [3, 0], [0, 0]]
    for k in range(len(points) + 1):
        result = closest_solution.kClosest(points, k)
        assert len(result) == k
        assert sorted(x * x + y * y for x, y in result) == sorted(
            x * x + y * y for x, y in points
        )[:k]
    assert closest_solution.kClosest([], 0) == []
    assert closest_solution.kClosest([[0, 0], [0, 0]], 2) == [[0, 0], [0, 0]]
    for values, k in (([], 1), ([[1, 2]], -1), ([[1]], 1), ([[1, 2, 3]], 0)):
        with pytest.raises(ValueError):
            closest_solution.kClosest(values, k)


def test_stream_matches_sorted_history_and_validates_initial_state():
    for initial, k, incoming in (
        ([4, 5, 8, 2], 3, [3, 5, 10, 9, 4]),
        ([], 1, [-2, 0, -2, 9]),
        ([3, 3], 3, [3, -1, 4]),
    ):
        stream = KthLargest(k, initial)
        history = initial.copy()
        for value in incoming:
            history.append(value)
            assert stream.add(value) == sorted(history, reverse=True)[k - 1]
        assert initial == history[: len(initial)]
    for k, values in ((0, []), (-1, []), (4, [1])):
        with pytest.raises(ValueError):
            KthLargest(k, values)

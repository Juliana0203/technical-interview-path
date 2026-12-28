import itertools
import random
import runpy
from pathlib import Path
from unittest.mock import patch

import pytest


TOPIC = Path(__file__).resolve().parents[1] / "python" / "algoritmos-ordenamiento-clasicos"
implementation = runpy.run_path(str(TOPIC / "algoritmos_ordenamiento_clasicos.py"))
exercises = TOPIC / "ejercicios"
sort_array = runpy.run_path(str(exercises / "sort_an_array_leetcode.py"))["Solution"]()
sort_colors = runpy.run_path(str(exercises / "sort_colors_leetcode.py"))["Solution"]()
merge_array = runpy.run_path(str(exercises / "merge_sorted_array_leetcode.py"))["Solution"]()
relative_sort = runpy.run_path(str(exercises / "relative_sort_array_leetcode.py"))["Solution"]()


def test_sorts_against_reference_with_duplicates_negatives_and_empty():
    algorithms = [implementation[name] for name in ("merge_sort", "quick_sort", "counting_sort")]
    for size in range(7):
        for values in itertools.product((-2, 0, 3), repeat=size):
            original = list(values)
            for algorithm in algorithms:
                output = algorithm(original)
                assert output == sorted(values)
                assert output is not original
                assert original == list(values)
            assert sort_array.sortArray(original) == sorted(values)
            assert original == list(values)


def test_quick_sort_handles_adversarial_pivots_and_many_duplicates():
    quick_sort = implementation["quick_sort"]
    with patch.dict(quick_sort.__globals__, {"randrange": lambda start, end: start}):
        values = list(range(1200))
        assert quick_sort(values) == values
        assert quick_sort(values[::-1]) == values
        assert quick_sort([7] * 5000) == [7] * 5000


def test_merge_sort_and_counting_sort_boundaries():
    rng = random.Random(12)
    values = [rng.randrange(-1000, 1001) for _ in range(5000)]
    for name in ("merge_sort", "counting_sort"):
        assert implementation[name](values) == sorted(values)
    assert implementation["counting_sort"]((-3, -3, -3)) == [-3, -3, -3]
    assert implementation["merge_sort"]([-(10**50), 10**50]) == [-(10**50), 10**50]


def test_sort_colors_exhaustive_and_validation_before_mutation():
    for size in range(7):
        for values in itertools.product(range(3), repeat=size):
            colors = list(values)
            assert sort_colors.sortColors(colors) is None
            assert colors == sorted(values)
    colors = [2, 0, 4]
    with pytest.raises(ValueError):
        sort_colors.sortColors(colors)
    assert colors == [2, 0, 4]


def test_merge_sorted_array_all_small_sorted_inputs():
    for m in range(4):
        for n in range(4):
            for first in itertools.combinations_with_replacement(range(-1, 2), m):
                for second in itertools.combinations_with_replacement(range(-1, 2), n):
                    target = list(first) + [0] * n
                    assert merge_array.merge(target, m, list(second), n) is None
                    assert target == sorted(first + second)
    for target, m, second, n in (([], -1, [], 0), ([0], 0, [], 0), ([], 0, [], 1)):
        with pytest.raises(ValueError):
            merge_array.merge(target, m, second, n)


def test_relative_sort_reference_and_invalid_inputs():
    assert relative_sort.relativeSortArray([], []) == []
    assert relative_sort.relativeSortArray([1000, 0, 2, 2, 0], [2, 1000]) == [
        2, 2, 1000, 0, 0
    ]
    for size in range(6):
        for values in itertools.product(range(3), repeat=size):
            order = list(dict.fromkeys(reversed(values)))
            rank = {value: index for index, value in enumerate(order)}
            expected = sorted(values, key=lambda value: rank.get(value, len(rank) + value))
            assert relative_sort.relativeSortArray(list(values), order) == expected
    for values, order in (([-1], []), ([1001], []), ([1], [1, 1]), ([1], [2])):
        with pytest.raises(ValueError):
            relative_sort.relativeSortArray(values, order)

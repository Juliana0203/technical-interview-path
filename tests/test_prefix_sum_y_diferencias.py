import itertools
import runpy
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
TOPIC = ROOT / "python" / "prefix-sum-y-diferencias"
implementation = runpy.run_path(str(TOPIC / "prefix_sum_y_diferencias.py"))
exercises = TOPIC / "ejercicios"
NumArray = runpy.run_path(
    str(exercises / "range_sum_query_immutable_leetcode.py")
)["NumArray"]
subarray_solution = runpy.run_path(
    str(exercises / "subarray_sum_equals_k_leetcode.py")
)["Solution"]()
NumMatrix = runpy.run_path(
    str(exercises / "range_sum_query_2d_immutable_leetcode.py")
)["NumMatrix"]
flight_solution = runpy.run_path(
    str(exercises / "corporate_flight_bookings_leetcode.py")
)["Solution"]()


def test_prefix_sums_and_range_queries_against_direct_sums():
    for size in range(6):
        for values in itertools.product((-2, 0, 3), repeat=size):
            prefix = implementation["build_prefix_sum"](values)
            assert prefix[0] == 0
            assert len(prefix) == size + 1
            for left in range(size):
                for right in range(left, size):
                    expected = sum(values[left : right + 1])
                    assert implementation["range_sum"](prefix, left, right) == expected


def test_prefix_range_validation():
    prefix = implementation["build_prefix_sum"]([4, -1])
    with pytest.raises(ValueError):
        implementation["range_sum"](prefix, 1, 0)
    for left, right in ((-1, 0), (0, 2)):
        with pytest.raises(IndexError):
            implementation["range_sum"](prefix, left, right)
    with pytest.raises(ValueError):
        implementation["range_sum"](prefix, 0, -1)


def test_subarray_sum_count_against_brute_force_with_negative_values():
    for size in range(7):
        for values in itertools.product((-1, 0, 2), repeat=size):
            for target in range(-3, 5):
                expected = sum(
                    sum(values[left:right]) == target
                    for left in range(size)
                    for right in range(left + 1, size + 1)
                )
                assert (
                    implementation["count_subarrays_with_sum"](values, target)
                    == expected
                )
                assert subarray_solution.subarraySum(list(values), target) == expected


def test_difference_array_updates_and_boundaries():
    assert implementation["apply_range_updates"](
        5, [(1, 3, 5), (2, 4, -2), (0, 0, 3)]
    ) == [3, 5, 3, 3, -2]
    assert implementation["apply_range_updates"](0, []) == []
    with pytest.raises(ValueError):
        implementation["apply_range_updates"](-1, [])
    with pytest.raises(ValueError):
        implementation["apply_range_updates"](3, [(2, 1, 4)])
    for update in ((-1, 1, 4), (0, 3, 4)):
        with pytest.raises(IndexError):
            implementation["apply_range_updates"](3, [update])
    with pytest.raises(IndexError):
        implementation["apply_range_updates"](0, [(0, 0, 1)])


def test_two_dimensional_prefix_queries():
    matrix = [
        [3, 0, 1, 4],
        [5, 6, 3, 2],
        [1, 2, 0, 1],
    ]
    prefix = implementation["build_2d_prefix_sum"](matrix)
    query = implementation["range_sum_2d"]
    for top in range(len(matrix)):
        for bottom in range(top, len(matrix)):
            for left in range(len(matrix[0])):
                for right in range(left, len(matrix[0])):
                    expected = sum(
                        matrix[row][column]
                        for row in range(top, bottom + 1)
                        for column in range(left, right + 1)
                    )
                    assert query(prefix, top, left, bottom, right) == expected
    with pytest.raises(ValueError):
        implementation["build_2d_prefix_sum"]([[1], [2, 3]])
    assert implementation["build_2d_prefix_sum"]([]) == [[0]]
    with pytest.raises(IndexError):
        query([[0]], 0, 0, 0, 0)
    with pytest.raises(ValueError):
        query(prefix, 2, 1, 1, 2)


def test_range_sum_query_immutable():
    array = NumArray([-2, 0, 3, -5, 2, -1])
    assert array.sumRange(0, 2) == 1
    assert array.sumRange(2, 5) == -1
    assert array.sumRange(0, 5) == -3
    assert NumArray([]).prefix == [0]
    with pytest.raises(IndexError):
        NumArray([]).sumRange(0, 0)
    with pytest.raises(IndexError):
        array.sumRange(2, 6)


def test_range_sum_query_2d_immutable():
    matrix = NumMatrix([[3, 0, 1], [5, 6, 3], [1, 2, 0]])
    assert matrix.sumRegion(0, 1, 2, 2) == 12
    assert matrix.sumRegion(1, 1, 1, 1) == 6
    with pytest.raises(IndexError):
        matrix.sumRegion(0, 0, 3, 1)
    with pytest.raises(ValueError):
        matrix.sumRegion(2, 0, 1, 1)
    with pytest.raises(ValueError):
        NumMatrix([[1, 2], [3]])


def test_corporate_flight_bookings_and_difference_end_marker():
    assert flight_solution.corpFlightBookings(
        [[1, 2, 10], [2, 3, 20], [2, 5, 25]], 5
    ) == [10, 55, 45, 25, 25]
    assert flight_solution.corpFlightBookings([[1, 1, 7]], 1) == [7]
    assert flight_solution.corpFlightBookings([], 0) == []

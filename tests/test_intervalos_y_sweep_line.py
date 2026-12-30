import itertools
import runpy
from pathlib import Path

import pytest


TOPIC = Path(__file__).resolve().parents[1] / "python" / "intervalos-y-sweep-line"
implementation = runpy.run_path(str(TOPIC / "intervalos_y_sweep_line.py"))
exercises = TOPIC / "ejercicios"
merge_solution = runpy.run_path(
    str(exercises / "merge_intervals_leetcode.py")
)["Solution"]()
insert_solution = runpy.run_path(
    str(exercises / "insert_interval_leetcode.py")
)["Solution"]()
remove_solution = runpy.run_path(
    str(exercises / "non_overlapping_intervals_leetcode.py")
)["Solution"]()
intersection_solution = runpy.run_path(
    str(exercises / "interval_list_intersections_leetcode.py")
)["Solution"]()


def interval_pool():
    return [(start, end) for start in range(-1, 3) for end in range(start, 3)]


def reference_merge(intervals):
    result = []
    for start, end in sorted(intervals):
        if result and start <= result[-1][1]:
            result[-1][1] = max(result[-1][1], end)
        else:
            result.append([start, end])
    return result


def test_merge_intervals_matches_reference_and_preserves_input():
    pool = interval_pool()
    for size in range(5):
        for intervals in itertools.combinations(pool, size):
            original = [list(interval) for interval in intervals]
            expected = reference_merge(original)
            assert implementation["merge_intervals"](original) == expected
            assert merge_solution.merge(original) == expected
            assert original == [list(interval) for interval in intervals]
    assert implementation["merge_intervals"]([]) == []
    with pytest.raises(ValueError):
        implementation["merge_intervals"]([[2, 1]])
    with pytest.raises(ValueError):
        implementation["merge_intervals"]([[1, 2, 3]])


def test_insert_interval_matches_merge_reference():
    pool = interval_pool()
    for size in range(4):
        for selected in itertools.combinations(pool, size):
            disjoint = sorted(
                [list(interval) for interval in selected],
                key=lambda interval: interval[0],
            )
            if any(disjoint[i][0] <= disjoint[i - 1][1] for i in range(1, size)):
                continue
            for new_interval in pool:
                expected = reference_merge(
                    disjoint + [list(new_interval)]
                )
                assert implementation["insert_interval"](
                    disjoint, new_interval
                ) == expected
                assert insert_solution.insert(disjoint, list(new_interval)) == expected
    assert implementation["insert_interval"]([], [2, 3]) == [[2, 3]]
    for intervals, new in (([[3, 4], [1, 2]], [0, 1]), ([[1, 3], [3, 5]], [7, 8])):
        with pytest.raises(ValueError):
            implementation["insert_interval"](intervals, new)
    with pytest.raises(ValueError):
        implementation["insert_interval"]([], [3, 2])


def test_minimum_removals_matches_all_compatible_subsets():
    pool = interval_pool()
    for size in range(5):
        for intervals in itertools.combinations(pool, size):
            maximum_kept = 0
            for mask in range(1 << size):
                chosen = sorted(
                    (intervals[i] for i in range(size) if mask & (1 << i)),
                    key=lambda interval: interval[1],
                )
                if all(chosen[i][0] >= chosen[i - 1][1] for i in range(1, len(chosen))):
                    maximum_kept = max(maximum_kept, len(chosen))
            expected = size - maximum_kept
            assert implementation["min_intervals_to_remove"](intervals) == expected
            assert remove_solution.eraseOverlapIntervals(
                [list(interval) for interval in intervals]
            ) == expected
    assert implementation["min_intervals_to_remove"]([]) == 0


def test_interval_intersections_match_pairwise_reference_and_endpoint_points():
    pool = interval_pool()
    for size_a in range(4):
        for first in itertools.combinations(pool, size_a):
            first = tuple(sorted(first))
            if any(first[i][0] <= first[i - 1][1] for i in range(1, len(first))):
                continue
            for size_b in range(4):
                for second in itertools.combinations(pool, size_b):
                    second = tuple(sorted(second))
                    if any(
                        second[i][0] <= second[i - 1][1]
                        for i in range(1, len(second))
                    ):
                        continue
                    expected = sorted(
                        [max(a[0], b[0]), min(a[1], b[1])]
                        for a in first
                        for b in second
                        if max(a[0], b[0]) <= min(a[1], b[1])
                    )
                    first_lists = [list(interval) for interval in first]
                    second_lists = [list(interval) for interval in second]
                    assert implementation["interval_intersections"](
                        first_lists, second_lists
                    ) == expected
                    assert intersection_solution.intervalIntersection(
                        first_lists, second_lists
                    ) == expected
    assert implementation["interval_intersections"]([], [[1, 2]]) == []
    assert implementation["interval_intersections"]([[2, 2]], [[2, 4]]) == [[2, 2]]
    with pytest.raises(ValueError):
        implementation["interval_intersections"]([[2, 3], [1, 1]], [])
    with pytest.raises(ValueError):
        implementation["interval_intersections"]([[1, 3], [3, 4]], [])


def test_sweep_line_closed_endpoint_order_and_brute_force():
    pool = interval_pool()
    for size in range(5):
        for intervals in itertools.combinations(pool, size):
            expected = max(
                (
                    sum(start <= point <= end for start, end in intervals)
                    for point in range(-1, 4)
                ),
                default=0,
            )
            assert implementation["max_concurrent_intervals"](intervals) == expected
    assert implementation["max_concurrent_intervals"]([[4, 4], [4, 5]]) == 2
    assert implementation["max_concurrent_intervals"]([]) == 0


def test_invalid_intervals_are_rejected():
    for algorithm, args in (
        ("merge_intervals", ([[3, 1]],)),
        ("insert_interval", ([], [5, 2])),
        ("min_intervals_to_remove", ([[0, 3, 4]],)),
        ("interval_intersections", ([[0, 2]], [[3, 1]])),
        ("max_concurrent_intervals", ([[1, 0]],)),
    ):
        with pytest.raises(ValueError):
            implementation[algorithm](*args)

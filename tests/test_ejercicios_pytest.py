"""Pruebas independientes para los ejercicios de LeetCode existentes."""

from copy import deepcopy
from pathlib import Path

import pytest


def exercise(load_module, topic, name):
    return load_module(topic, Path("ejercicios") / f"{name}_leetcode.py")


@pytest.mark.parametrize(
    ("topic", "name", "method", "args", "expected"),
    [
        ("arrays", "product-of-array-except-self", "productExceptSelf", ([1, 0, -2, 0],), [0, 0, 0, 0]),
        ("arrays", "product-of-array-except-self", "productExceptSelf", ([1, 2, 3, 4],), [24, 12, 8, 6]),
        ("busqueda-binaria", "binary-search", "search", ([], 1), -1),
        ("busqueda-binaria", "binary-search", "search", ([-3, 0, 2], -3), 0),
        ("busqueda-binaria", "search-insert-position", "searchInsert", ([1, 3, 5], 4), 2),
        ("busqueda-binaria", "search-insert-position", "searchInsert", ([], 0), 0),
        ("busqueda-binaria", "search-in-rotated-sorted-array", "search", ([4, 5, 0, 1, 2], 0), 2),
        ("busqueda-binaria", "search-in-rotated-sorted-array", "search", ([1], 0), -1),
        ("conjuntos", "happy-number", "isHappy", (1,), True),
        ("conjuntos", "happy-number", "isHappy", (2,), False),
        ("conjuntos", "longest-consecutive-sequence", "longestConsecutive", ([],), 0),
        ("conjuntos", "longest-consecutive-sequence", "longestConsecutive", ([-2, 0, -1, -1],), 3),
        ("grafos-representacion-dfs-bfs", "find-if-path-exists-in-graph", "validPath", (1, [], 0, 0), True),
        ("grafos-representacion-dfs-bfs", "find-if-path-exists-in-graph", "validPath", (3, [[0, 1]], 0, 2), False),
        ("grafos-representacion-dfs-bfs", "number-of-islands", "numIslands", ([],), 0),
        ("grafos-representacion-dfs-bfs", "number-of-islands", "numIslands", ([["1", "0"], ["0", "1"]],), 2),
        ("heaps-y-priority-queues", "kth-largest-element-in-an-array", "findKthLargest", ([3, 3, -1], 2), 3),
        ("heaps-y-priority-queues", "last-stone-weight", "lastStoneWeight", ([1, 1],), 0),
        ("heaps-y-priority-queues", "last-stone-weight", "lastStoneWeight", ([4],), 4),
        ("manipulacion-de-bits", "counting-bits", "countBits", (0,), [0]),
        ("manipulacion-de-bits", "counting-bits", "countBits", (5,), [0, 1, 1, 2, 1, 2]),
        ("manipulacion-de-bits", "number-of-1-bits", "hammingWeight", (0,), 0),
        ("manipulacion-de-bits", "number-of-1-bits", "hammingWeight", (2**32 - 1,), 32),
        ("manipulacion-de-bits", "reverse-bits", "reverseBits", (1,), 2**31),
        ("manipulacion-de-bits", "reverse-bits", "reverseBits", (0,), 0),
        ("manipulacion-de-bits", "single-number", "singleNumber", ([-1, 2, 2],), -1),
        ("pilas-y-colas", "valid-parentheses", "isValid", ("",), True),
        ("pilas-y-colas", "valid-parentheses", "isValid", ("([)]",), False),
        ("pilas-y-colas", "evaluate-reverse-polish-notation", "evalRPN", (["-7", "3", "/"],), -2),
        ("tablas-hash", "isomorphic-strings", "isIsomorphic", ("", ""), True),
        ("tablas-hash", "isomorphic-strings", "isIsomorphic", ("ab", "aa"), False),
        ("tablas-hash", "ransom-note", "canConstruct", ("aa", "aab"), True),
        ("tablas-hash", "ransom-note", "canConstruct", ("aa", "ab"), False),
        ("two-pointers-y-sliding-window", "longest-substring-without-repeating-characters", "lengthOfLongestSubstring", ("abba",), 2),
        ("two-pointers-y-sliding-window", "longest-substring-without-repeating-characters", "lengthOfLongestSubstring", ("",), 0),
        ("two-pointers-y-sliding-window", "minimum-size-subarray-sum", "minSubArrayLen", (7, [2, 3, 1, 2, 4, 3]), 2),
        ("two-pointers-y-sliding-window", "minimum-size-subarray-sum", "minSubArrayLen", (10, [1]), 0),
        ("two-pointers-y-sliding-window", "two-sum-ii", "twoSum", ([3, 3], 6), [1, 2]),
    ],
)
def test_solutions(load_module, topic, name, method, args, expected):
    module = exercise(load_module, topic, name)
    assert getattr(module["Solution"](), method)(*deepcopy(args)) == expected


@pytest.mark.parametrize(
    ("name", "function", "args", "expected"),
    [
        ("contains-duplicate", "containsDuplicate", ([],), False),
        ("contains-duplicate", "containsDuplicate", ([-1, 0, -1],), True),
        ("two-sum", "twoSum", ([3, 3], 6), [0, 1]),
        ("two-sum", "twoSum", ([1], 2), []),
        ("valid-anagram", "isAnagram", ("aab", "aba"), True),
        ("valid-anagram", "isAnagramManual", ("aab", "abb"), False),
        ("valid-anagram", "isAnagramManual", ("", ""), True),
        ("valid-palindrome", "isPalindrome", ("",), True),
        ("valid-palindrome", "isPalindrome", ("A man, a plan, a canal: Panama",), True),
        ("valid-palindrome", "isPalindrome", ("race a car",), False),
    ],
)
def test_complexity_exercises(load_module, name, function, args, expected):
    module = exercise(load_module, "complejidad-algoritmica", name)
    assert module[function](*args) == expected


@pytest.mark.parametrize(
    ("name", "method", "values", "argument", "prefix"),
    [
        ("remove-element", "removeElement", [3, 2, 2, 3], 3, [2, 2]),
        ("remove-element", "removeElement", [], 0, []),
        ("remove-duplicates-from-sorted-array", "removeDuplicates", [-1, -1, 0, 0], None, [-1, 0]),
        ("remove-duplicates-from-sorted-array", "removeDuplicates", [], None, []),
    ],
)
def test_array_compaction(load_module, name, method, values, argument, prefix):
    solver = exercise(load_module, "arrays", name)["Solution"]()
    actual = values.copy()
    args = (actual,) if argument is None else (actual, argument)
    length = getattr(solver, method)(*args)
    assert length == len(prefix) and actual[:length] == prefix


def test_intersection_and_grouping_ignore_output_order(load_module):
    intersection = exercise(load_module, "conjuntos", "intersection-of-two-arrays")["Solution"]()
    assert set(intersection.intersection([2, 2, -1], [2, 2, -1])) == {2, -1}
    assert intersection.intersection([], [1]) == []
    groups = exercise(load_module, "tablas-hash", "group-anagrams")["Solution"]()
    actual = groups.groupAnagrams(["", "", "eat", "tea", "bat"])
    assert sorted(sorted(group) for group in actual) == [["", ""], ["bat"], ["eat", "tea"]]


def test_flood_fill_and_reverse_string_mutate_in_place(load_module):
    fill = exercise(load_module, "grafos-representacion-dfs-bfs", "flood-fill")["Solution"]()
    image = [[1, 1], [1, 0]]
    assert fill.floodFill(image, 0, 0, 2) is image
    assert image == [[2, 2], [2, 0]]
    assert fill.floodFill(image, 0, 0, 2) is image
    reverse = exercise(load_module, "two-pointers-y-sliding-window", "reverse-string")["Solution"]()
    letters = ["a", "b", "c"]
    assert reverse.reverseString(letters) is None
    assert letters == ["c", "b", "a"]
    assert reverse.reverseString([]) is None


def test_stateful_heap_and_stack_exercises(load_module):
    kth = exercise(load_module, "heaps-y-priority-queues", "kth-largest-element-in-a-stream")["KthLargest"]
    stream = kth(3, [4, 5, 8, 2])
    assert [stream.add(x) for x in (3, 5, 10, 9, 4)] == [4, 5, 5, 8, 8]
    with pytest.raises(ValueError):
        kth(0, [])
    stack = exercise(load_module, "pilas-y-colas", "min-stack")["MinStack"]()
    for action in (stack.pop, stack.top, stack.getMin):
        with pytest.raises(IndexError):
            action()
    for value in (0, -1, -1):
        stack.push(value)
    stack.pop()
    assert stack.getMin() == -1 and stack.top() == -1


def test_bst_exercises(load_module):
    depth = exercise(load_module, "arboles-binarios-y-bst", "maximum-depth-of-binary-tree")
    node = depth["TreeNode"]
    assert depth["Solution"]().maxDepth(None) == 0
    assert depth["Solution"]().maxDepth(node(1, node(2, node(3)))) == 3
    search = exercise(load_module, "arboles-binarios-y-bst", "search-in-a-binary-search-tree")
    root = search["TreeNode"](2, search["TreeNode"](1), search["TreeNode"](3))
    assert search["Solution"]().searchBST(root, 1) is root.left
    assert search["Solution"]().searchBST(root, 4) is None
    valid = exercise(load_module, "arboles-binarios-y-bst", "validate-binary-search-tree")
    node = valid["TreeNode"]
    assert valid["Solution"]().isValidBST(None)
    assert not valid["Solution"]().isValidBST(node(5, node(3), node(7, node(4))))
    assert not valid["Solution"]().isValidBST(node(1, node(1)))


def linked_list(node, values):
    head = None
    for value in reversed(values):
        head = node(value, head)
    return head


def list_values(head):
    values = []
    while head is not None:
        values.append(head.val)
        head = head.next
    return values


def test_linked_list_exercises(load_module):
    cycle = exercise(load_module, "listas-enlazadas", "linked-list-cycle")
    assert not cycle["hasCycle"](None)
    head = cycle["ListNode"](0)
    assert not cycle["hasCycle"](head)
    head.next = head
    assert cycle["hasCycle"](head)

    merge = exercise(load_module, "listas-enlazadas", "merge-two-sorted-lists")
    node = merge["ListNode"]
    assert merge["mergeTwoLists"](None, None) is None
    result = merge["mergeTwoLists"](linked_list(node, [-1, 2]), linked_list(node, [-1, 3]))
    assert list_values(result) == [-1, -1, 2, 3]

    remove = exercise(load_module, "listas-enlazadas", "remove-nth-node-from-end-of-list")
    node = remove["ListNode"]
    assert remove["removeNthFromEnd"](node(1), 1) is None
    assert list_values(remove["removeNthFromEnd"](linked_list(node, [1, 2, 3]), 3)) == [2, 3]

    reverse = exercise(load_module, "listas-enlazadas", "reverse-linked-list")
    node = reverse["ListNode"]
    assert reverse["reverseList"](None) is None
    assert list_values(reverse["reverseList"](linked_list(node, [1, 2, 3]))) == [3, 2, 1]

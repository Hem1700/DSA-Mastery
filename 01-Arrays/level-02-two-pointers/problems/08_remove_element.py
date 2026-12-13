"""
Problem: Remove Element
Difficulty: Easy
Pattern: Two pointers (slow/fast, in-place filter)
LeetCode: https://leetcode.com/problems/remove-element/

Given an array nums and a value val, remove all occurrences of val IN-PLACE.
Return the new length k. The first k elements of nums should hold the kept
values (in any order); the rest can be anything.

Example:
    nums = [3, 2, 2, 3], val = 3
    After: k = 2, nums[:2] in some order == [2, 2]

    nums = [0, 1, 2, 2, 3, 0, 4, 2], val = 2
    After: k = 5, nums[:5] contains {0, 0, 1, 3, 4}

Constraints:
    - 0 <= len(nums) <= 100

Hints:
    1. Classic slow/fast pattern. `slow` is next write position; `fast` scans.
    2. If nums[fast] != val, write it to nums[slow] and advance slow.
    3. The final length is `slow`.

Follow-up: if val is RARE in the array, you do many useless writes. Can you avoid
    them by swapping from the back? (Hint: `right` pointer at n-1, swap-and-shrink.)
"""
from typing import List


def remove_element(nums: List[int], val: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    a = [3, 2, 2, 3]
    k = remove_element(a, 3)
    assert k == 2 and sorted(a[:k]) == [2, 2], (k, a)

    b = [0, 1, 2, 2, 3, 0, 4, 2]
    k = remove_element(b, 2)
    assert k == 5 and sorted(b[:k]) == [0, 0, 1, 3, 4], (k, b)

    c = []
    assert remove_element(c, 1) == 0

    d = [1, 1, 1]
    k = remove_element(d, 1)
    assert k == 0, (k, d)
    print("All tests passed!")

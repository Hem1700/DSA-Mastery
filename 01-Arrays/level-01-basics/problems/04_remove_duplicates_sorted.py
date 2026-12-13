"""
Problem: Remove Duplicates from Sorted Array
Difficulty: Easy
Pattern: Two pointers (slow/fast)
LeetCode: https://leetcode.com/problems/remove-duplicates-from-sorted-array/

Given a sorted array nums, remove duplicates IN-PLACE so that each element
appears only once. Return the new length k. The first k elements of nums
should hold the deduped values; the rest can be anything.

Do not allocate a second array.

Example:
    Input:  nums = [1, 1, 2, 3, 3, 4]
    After:  nums = [1, 2, 3, 4, _, _]   (underscores: don't care)
    Return: 4

Constraints:
    - 0 <= len(nums) <= 10^5
    - nums is sorted non-decreasing.

Hints:
    1. Have a "write pointer" (slow) and a "read pointer" (fast).
    2. The write pointer tracks where the next unique value should go.
    3. If nums[fast] differs from nums[slow], copy it and advance slow.
    4. The final length is slow + 1 (assuming you started with slow=0).
"""
from typing import List


def remove_duplicates(nums: List[int]) -> int:
    writer = 0
    for reader in range(1, len(nums)):
        if nums[reader] != nums[writer]:
            writer += 1
            nums[writer] = nums[reader]
    return writer + 1 if nums else 0

if __name__ == "__main__":
    a = [1, 1, 2, 3, 3, 4]
    k = remove_duplicates(a)
    assert k == 4 and a[:k] == [1, 2, 3, 4], (k, a)

    b = [1, 1, 1]
    k = remove_duplicates(b)
    assert k == 1 and b[:k] == [1], (k, b)

    c = []
    k = remove_duplicates(c)
    assert k == 0, (k, c)

    d = [1, 2, 3]
    k = remove_duplicates(d)
    assert k == 3 and d[:k] == [1, 2, 3], (k, d)

    print("All tests passed!")

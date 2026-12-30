"""
Problem: Merge Sorted Array
Difficulty: Easy (trickier than it looks)
Pattern: Two pointers from the back
LeetCode: https://leetcode.com/problems/merge-sorted-array/

You have two sorted arrays nums1 and nums2.
nums1 has size m+n: the first m slots are the real numbers, and the last n
slots are placeholder zeros for incoming data.
Merge nums2 into nums1 IN PLACE so that nums1 ends up sorted.

Example:
    Input:  nums1 = [1,2,3,0,0,0], m=3
            nums2 = [2,5,6],       n=3
    After:  nums1 = [1,2,2,3,5,6]

Constraints:
    - 0 <= m, n <= 200
    - nums1.length == m + n

Hints:
    1. Merging forward would overwrite values in nums1 before you read them.
    2. Merge BACKWARD into the tail of nums1 (which is empty space).
    3. Three pointers: i=m-1, j=n-1, k=m+n-1.
    4. Compare nums1[i] vs nums2[j], write the bigger to nums1[k], step appropriately.
    5. If nums2 runs out first, you're done (nums1 is already in place).
       If nums1 runs out first, copy the rest of nums2 into nums1[:j+1].
"""
from typing import List


def merge(nums1: List[int], m: int, nums2: List[int], n: int) -> None:
    i = m - 1
    j = n - 1
    k = m + n - 1
    while j >= 0:
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[k] = nums1[i]
            i -= 1
        else:
            nums1[k] = nums2[j]
            j -= 1
        k -= 1


if __name__ == "__main__":
    a1 = [1, 2, 3, 0, 0, 0]
    merge(a1, 3, [2, 5, 6], 3)
    assert a1 == [1, 2, 2, 3, 5, 6], a1

    a2 = [1]
    merge(a2, 1, [], 0)
    assert a2 == [1], a2

    a3 = [0]
    merge(a3, 0, [1], 1)
    assert a3 == [1], a3

    a4 = [4, 5, 6, 0, 0, 0]
    merge(a4, 3, [1, 2, 3], 3)
    assert a4 == [1, 2, 3, 4, 5, 6], a4

    print("All tests passed!")

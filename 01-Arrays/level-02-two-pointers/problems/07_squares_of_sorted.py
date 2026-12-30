"""
Problem: Squares of a Sorted Array
Difficulty: Easy (but the O(n) solution is non-obvious)
Pattern: Two pointers from opposite ends, filling result from the back
LeetCode: https://leetcode.com/problems/squares-of-a-sorted-array/

Given a sorted-ascending array (may contain negatives), return a NEW array
of the SQUARES of each number, also sorted ascending. O(n) required.

Example:
    [-4, -1, 0, 3, 10]       -> [0, 1, 9, 16, 100]
    [-7, -3, 2, 3, 11]       -> [4, 9, 9, 49, 121]

Constraints:
    - 1 <= len(nums) <= 10^4
    - nums is sorted non-decreasing.

Hints:
    1. The brute force: square everything (O(n)), then sort (O(n log n)). We want O(n).
    2. Observation: the LARGEST squares live at the two ends of the original array
       (the most negative or the most positive).
    3. Two pointers left=0, right=n-1. Compare abs(nums[left]) vs abs(nums[right]).
       Put the bigger square at the END of the result; advance that pointer inward.
    4. Fill result from index n-1 down to 0.
"""
from typing import List


def sorted_squares(nums: List[int]) -> List[int]:
    # squared = [x **2 for x in nums]
    # nums = sorted(squared)
    # return nums
    # The above results time complexity is O(nlogn)
    # Below will use two pointers and time complexity is O(n)
    m = len(nums)
    result = [0] * m
    i = 0
    j = m-1
    k = m-1
    while i <= j :
        if nums[i]**2 > nums [j] **2:
            result[k] = nums[i]**2
            i+=1
        else:
            result[k] = nums[j]**2
            j-=1
        k-=1

    return result




if __name__ == "__main__":
    assert sorted_squares([-4, -1, 0, 3, 10]) == [0, 1, 9, 16, 100]
    assert sorted_squares([-7, -3, 2, 3, 11]) == [4, 9, 9, 49, 121]
    assert sorted_squares([1]) == [1]
    assert sorted_squares([-5, -3, -2, -1]) == [1, 4, 9, 25]
    assert sorted_squares([0, 0, 0]) == [0, 0, 0]
    print("All tests passed!")

"""
Problem: 3Sum
Difficulty: Medium
Pattern: Sort + fix one + two pointers

Given an integer array nums, return all UNIQUE triplets [a, b, c] such that
a + b + c == 0. No duplicate triplets.

Example:
    Input:  [-1, 0, 1, 2, -1, -4]
    Output: [[-1, -1, 2], [-1, 0, 1]]

Constraints:
    - 3 <= len(nums) <= 3000
    - -10^5 <= nums[i] <= 10^5

Hints:
    1. Sort the array first. This makes dedup trivial.
    2. Loop i from 0 to n-3. Skip duplicate i values.
    3. For each i, two-pointer the rest (left=i+1, right=n-1) looking for
       sum == -nums[i].
    4. When you find a triplet, skip duplicate left and right values.
"""
from typing import List


def three_sum(nums: List[int]) -> List[List[int]]:
    # Your code here
    pass


if __name__ == "__main__":
    def canon(xss):
        return sorted(sorted(x) for x in xss)

    assert canon(three_sum([-1, 0, 1, 2, -1, -4])) == canon([[-1, -1, 2], [-1, 0, 1]])
    assert three_sum([0, 1, 1]) == []
    assert canon(three_sum([0, 0, 0])) == canon([[0, 0, 0]])
    assert canon(three_sum([0, 0, 0, 0])) == canon([[0, 0, 0]])
    print("All tests passed!")

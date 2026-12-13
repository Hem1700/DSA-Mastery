"""
Problem: Wiggle Sort
Difficulty: Medium
Pattern: Greedy swap (no full sort needed)
LeetCode: https://leetcode.com/problems/wiggle-sort-ii/

Reorder nums so that nums[0] <= nums[1] >= nums[2] <= nums[3] >= nums[4] ...
Multiple valid answers exist. In-place.

Example:
    [3, 5, 2, 1, 6, 4] -> [3, 5, 1, 6, 2, 4]   (one valid)

Constraints:
    - 1 <= len(nums) <= 5000
    - 0 <= nums[i] <= 10^4

Hints:
    - Brute: sort, then swap adjacent pairs. O(n log n).
    - Clever (O(n)): walk i from 0 to n-1.
         * On even i, we want nums[i] <= nums[i+1]. If not, swap them.
         * On odd i, we want nums[i] >= nums[i+1]. If not, swap them.
      Each swap only touches the boundary it fixes; it never breaks the previous pair.
      (Prove why: a swap at position i can only lower nums[i] or raise it,
      never both; and nums[i-1] relative to the new nums[i] still holds given
      the previous invariant.)
"""
from typing import List


def wiggle_sort(nums: List[int]) -> None:
    # Your code here (modify in place)
    pass


if __name__ == "__main__":
    def is_wiggled(a):
        for i in range(len(a) - 1):
            if i % 2 == 0 and a[i] > a[i + 1]:
                return False
            if i % 2 == 1 and a[i] < a[i + 1]:
                return False
        return True

    for inp in [[3, 5, 2, 1, 6, 4], [1, 2, 3, 4, 5], [5, 4, 3, 2, 1], [1], [2, 1]]:
        a = list(inp)
        wiggle_sort(a)
        assert sorted(a) == sorted(inp)
        assert is_wiggled(a), (inp, a)
    print("All tests passed!")

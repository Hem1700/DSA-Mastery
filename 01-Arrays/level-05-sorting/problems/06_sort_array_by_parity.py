"""
Problem: Sort Array by Parity
Difficulty: Easy
Pattern: Two pointers partition (Dutch flag's little brother)
LeetCode: https://leetcode.com/problems/sort-array-by-parity/

Rearrange nums so that every EVEN number appears before every ODD number.
Order within each group doesn't matter. In-place is encouraged.

Example:
    [3, 1, 2, 4] -> [2, 4, 3, 1] or [4, 2, 3, 1] etc. (any valid)

Constraints:
    - 1 <= len(nums) <= 5000
    - 0 <= nums[i] <= 5000

Hints:
    1. Two pointers: left at 0, right at n-1.
    2. If nums[left] is even, left++.
    3. Else if nums[right] is odd, right--.
    4. Else swap and advance both.
    5. Stop when left >= right. This is O(n), O(1).

Alternative (easier): stable partition — slow/fast where slow writes evens first.
"""
from typing import List


def sort_array_by_parity(nums: List[int]) -> List[int]:
    # Your code here (may modify in place)
    pass


if __name__ == "__main__":
    def is_valid(result, original):
        if sorted(result) != sorted(original):
            return False
        seen_odd = False
        for x in result:
            if x % 2 == 1:
                seen_odd = True
            elif seen_odd:
                return False
        return True

    for inp in [[3, 1, 2, 4], [0], [1], [2, 4, 6, 1, 3, 5], [1, 3, 5, 2, 4]]:
        out = sort_array_by_parity(list(inp))
        assert is_valid(out, inp), (inp, out)
    print("All tests passed!")

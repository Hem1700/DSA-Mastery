"""
Problem: Subarray Sums Divisible by K
Difficulty: Medium
Pattern: Prefix sum modulo K + counting hashmap
LeetCode: https://leetcode.com/problems/subarray-sums-divisible-by-k/

Return the NUMBER of contiguous non-empty subarrays whose sum is divisible by k.

Example:
    nums = [4, 5, 0, -2, -3, 1], k = 5 -> 7
    (subarrays: [4,5,0,-2,-3,1], [5], [5,0], [5,0,-2,-3], [0], [0,-2,-3], [-2,-3])

Constraints:
    - 1 <= len(nums) <= 3 * 10^4
    - -10^4 <= nums[i] <= 10^4
    - 2 <= k <= 10^4

Hints:
    1. sum(nums[i..j]) % k == 0 iff prefix[j+1] % k == prefix[i] % k.
    2. Walk nums with running prefix % k.
    3. Hashmap: remainder -> count seen. Seed {0: 1} for the empty prefix.
    4. For current remainder r, answer += seen.get(r, 0). THEN increment seen[r].
    5. Python's % handles negatives correctly (always >= 0), so no special case.

This is the counting cousin of "Subarray Sum Equals K" (#03 in this level).
"""
from typing import List


def subarrays_div_by_k(nums: List[int], k: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert subarrays_div_by_k([4, 5, 0, -2, -3, 1], 5) == 7
    assert subarrays_div_by_k([5], 9) == 0
    assert subarrays_div_by_k([-1, 2, 9], 2) == 2
    assert subarrays_div_by_k([5], 5) == 1
    print("All tests passed!")

"""
Problem: Koko Eating Bananas
Difficulty: Medium
Pattern: Binary search on the answer  (THE pattern worth mastering)
LeetCode: https://leetcode.com/problems/koko-eating-bananas/

Koko has piles of bananas (piles[i] = count in pile i). She eats k bananas
per hour. If a pile has fewer than k, she eats the whole pile and waits
until the next hour. Find the MINIMUM k such that she can finish all piles
in h hours.

Example:
    piles = [3, 6, 7, 11], h = 8  -> 4
    piles = [30, 11, 23, 4, 20], h = 5  -> 30
    piles = [30, 11, 23, 4, 20], h = 6  -> 23

Constraints:
    - 1 <= len(piles) <= 10^4
    - 1 <= piles[i] <= 10^9
    - len(piles) <= h <= 10^9

Hints:
    1. The predicate "can finish in h hours at rate k" is monotonic:
       if rate k works, then any k' > k also works.
    2. Binary search over k in [1, max(piles)].
    3. For a candidate k, hours needed = sum(ceil(pile / k)) = sum((pile + k - 1) // k).
    4. Find the smallest k where hours <= h.
"""
import math
from typing import List


def min_eating_speed(piles: List[int], h: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert min_eating_speed([3, 6, 7, 11], 8) == 4
    assert min_eating_speed([30, 11, 23, 4, 20], 5) == 30
    assert min_eating_speed([30, 11, 23, 4, 20], 6) == 23
    assert min_eating_speed([1], 1) == 1
    assert min_eating_speed([312884470], 312884469) == 2
    print("All tests passed!")

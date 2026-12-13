"""
Problem: Russian Doll Envelopes
Difficulty: Hard
Pattern: 2D sort trick + LIS
LeetCode: https://leetcode.com/problems/russian-doll-envelopes/

You have envelopes [w, h]. One fits inside another iff BOTH dimensions are
STRICTLY smaller. Return the MAX number of envelopes you can nest Russian-doll style.

Example:
    [[5,4],[6,4],[6,7],[2,3]] -> 3    (2,3 -> 5,4 -> 6,7)

Constraints:
    - 1 <= len(envelopes) <= 10^5

Hints:
    1. Sort by width ASCENDING, and by height DESCENDING on width ties.
       Reason: among envelopes with the same width, we can pick at most one,
       so sorting heights descending prevents two same-width envelopes from
       both appearing in an increasing height sequence.
    2. Now extract heights only and compute the LIS length (strictly increasing).
    3. Use the O(n log n) patience-sort LIS from Level 8.

This is one of the most elegant "reduce to a known problem" tricks in interviews.
"""
import bisect
from typing import List


def max_envelopes(envelopes: List[List[int]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert max_envelopes([[5, 4], [6, 4], [6, 7], [2, 3]]) == 3
    assert max_envelopes([[1, 1], [1, 1], [1, 1]]) == 1
    assert max_envelopes([[5, 4]]) == 1
    assert max_envelopes([[4, 5], [4, 6], [6, 7], [2, 3], [1, 1]]) == 4
    assert max_envelopes([[10, 8], [1, 12], [6, 15], [2, 18]]) == 2
    print("All tests passed!")

"""
Problem: Candy
Difficulty: Hard
Pattern: Two-pass greedy (left-to-right, then right-to-left)
LeetCode: https://leetcode.com/problems/candy/

Children stand in a line; each has a rating. You distribute candies so that:
    1. Each child gets at least 1 candy.
    2. Children with a HIGHER rating than an IMMEDIATE neighbor get more candy.
Return the MINIMUM total candies required.

Example:
    [1, 0, 2]      -> 5    (2, 1, 2)
    [1, 2, 2]      -> 4    (1, 2, 1)
    [1, 3, 4, 5, 2] -> 11  (1, 2, 3, 4, 1)

Constraints:
    - 1 <= len(ratings) <= 2 * 10^4

Hints:
    1. Make an array `c = [1] * n`.
    2. Left-to-right: if ratings[i] > ratings[i-1], c[i] = c[i-1] + 1.
    3. Right-to-left: if ratings[i] > ratings[i+1], c[i] = max(c[i], c[i+1] + 1).
    4. Sum c.

Why two passes? One pass handles "I'm higher than my LEFT neighbor." The other
    handles "I'm higher than my RIGHT neighbor." A single pass can't satisfy both
    because you need lookahead.

Follow-up: O(1) extra space with a peak/valley sweep. Not required to know;
    nice flex if you've got time.
"""
from typing import List


def candy(ratings: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert candy([1, 0, 2]) == 5
    assert candy([1, 2, 2]) == 4
    assert candy([1, 3, 4, 5, 2]) == 11
    assert candy([1]) == 1
    assert candy([1, 2, 3, 4, 5]) == 15
    assert candy([5, 4, 3, 2, 1]) == 15
    print("All tests passed!")

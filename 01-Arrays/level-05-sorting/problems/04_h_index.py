"""
Problem: H-Index
Difficulty: Medium
Pattern: Sort + scan  (also: counting sort O(n))
LeetCode: https://leetcode.com/problems/h-index/

Given an array citations where citations[i] is the number of citations a
researcher received for their i-th paper, return their h-index:
the largest h such that they have published at least h papers that have
each been cited at least h times.

Example:
    Input:  [3, 0, 6, 1, 5]
    Output: 3    (3 papers with >= 3 citations: 3, 6, 5)

    Input:  [1, 3, 1]
    Output: 1

Constraints:
    - 1 <= len(citations) <= 5000
    - 0 <= citations[i] <= 1000

Hints (sort approach, O(n log n)):
    1. Sort descending. After sorting, scan with i (0-indexed):
       citations[i] is the (i+1)-th largest citation count.
    2. The h-index is the largest i+1 such that citations[i] >= i+1.
    3. If citations[i] < i+1 for the first time at index i, return i.

Hints (counting, O(n)):
    1. buckets[j] counts papers with citations == j (cap at n).
    2. Scan buckets from n down to 0, accumulating total; return first j where total >= j.
"""
from typing import List


def h_index(citations: List[int]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert h_index([3, 0, 6, 1, 5]) == 3
    assert h_index([1, 3, 1]) == 1
    assert h_index([0]) == 0
    assert h_index([100]) == 1
    assert h_index([0, 0, 0]) == 0
    assert h_index([4, 4, 4, 4]) == 4
    print("All tests passed!")

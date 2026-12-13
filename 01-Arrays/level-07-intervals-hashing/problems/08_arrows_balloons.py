"""
Problem: Minimum Number of Arrows to Burst Balloons
Difficulty: Medium
Pattern: Sort + greedy sweep
LeetCode: https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/

Balloons are represented as pairs [xstart, xend] on a 1D x-axis. An arrow
shot straight up at coordinate x bursts every balloon where xstart <= x <= xend.
Return the MINIMUM number of arrows needed to burst all balloons.

Example:
    [[10,16],[2,8],[1,6],[7,12]]        -> 2
    [[1,2],[3,4],[5,6],[7,8]]           -> 4
    [[1,2],[2,3],[3,4],[4,5]]           -> 2

Constraints:
    - 1 <= len(points) <= 10^5

Hints:
    1. Sort by END coordinate.
    2. Fire first arrow at points[0][1] (the end of the leftmost interval).
       It pops every balloon whose START <= that arrow.
    3. Iterate: when you meet a balloon whose start > current_arrow, fire a new one at its end.
    4. Count arrows fired.

Watch the "touching counts" clause — compare with <=, not <.
"""
from typing import List


def find_min_arrow_shots(points: List[List[int]]) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert find_min_arrow_shots([[10, 16], [2, 8], [1, 6], [7, 12]]) == 2
    assert find_min_arrow_shots([[1, 2], [3, 4], [5, 6], [7, 8]]) == 4
    assert find_min_arrow_shots([[1, 2], [2, 3], [3, 4], [4, 5]]) == 2
    assert find_min_arrow_shots([[1, 2]]) == 1
    assert find_min_arrow_shots([]) == 0
    print("All tests passed!")

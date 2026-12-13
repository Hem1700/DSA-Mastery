"""
Problem: Capacity to Ship Packages Within D Days
Difficulty: Medium
Pattern: Binary search on the answer  (classic variant worth memorizing)
LeetCode: https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/

A conveyor belt has packages with weights nums[i]. You must ship them in
order within D days. Each day's shipment weight cannot exceed the ship's
capacity. Return the LEAST capacity that can ship them all within D days.

Example:
    weights = [1,2,3,4,5,6,7,8,9,10], days = 5 -> 15
    weights = [3,2,2,4,1,4], days = 3          -> 6
    weights = [1,2,3,1,1], days = 4            -> 3

Constraints:
    - 1 <= days <= len(weights) <= 5 * 10^4
    - 1 <= weights[i] <= 500

Hints:
    1. Capacity must be at least max(weights) (to fit the largest package).
    2. Capacity at most sum(weights) (one-day shipment).
    3. Binary search cap in [max(weights), sum(weights)].
    4. Feasibility check: simulate. Walk weights; if adding exceeds cap, start a new day.
       Count days; return days <= D.
    5. Find the smallest feasible capacity.
"""
from typing import List


def ship_within_days(weights: List[int], days: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert ship_within_days([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 15
    assert ship_within_days([3, 2, 2, 4, 1, 4], 3) == 6
    assert ship_within_days([1, 2, 3, 1, 1], 4) == 3
    assert ship_within_days([1], 1) == 1
    print("All tests passed!")

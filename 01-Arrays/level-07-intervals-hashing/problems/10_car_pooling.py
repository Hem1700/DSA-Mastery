"""
Problem: Car Pooling
Difficulty: Medium
Pattern: Sweep line (diff array / +p at pickup, -p at dropoff)
LeetCode: https://leetcode.com/problems/car-pooling/

You have capacity empty seats and a list of trips [num_passengers, start, end].
Trip means at location start pick up num_passengers; at location end drop them off.
Return True iff you can complete all trips without exceeding capacity at any point.

Example:
    trips = [[2,1,5],[3,3,7]], capacity = 4  -> False  (5 passengers between 3 and 5)
    trips = [[2,1,5],[3,3,7]], capacity = 5  -> True
    trips = [[2,1,5],[3,5,7]], capacity = 3  -> True   (dropoff at 5 frees up seats)

Constraints:
    - 1 <= len(trips) <= 1000
    - 0 <= start < end <= 1000
    - 1 <= capacity, num_passengers <= 10^5

Hints (sweep):
    1. Build a change array delta of length 1001: delta[start] += p, delta[end] -= p.
       Dropoff happens BEFORE pickup at that coordinate, so there's no off-by-one.
    2. Walk delta with running sum; if it ever exceeds capacity, False.
    3. O(n + max_coord).

Alt (events): sort pickup and dropoff events (dropoffs first at ties) and scan.
"""
from typing import List


def car_pooling(trips: List[List[int]], capacity: int) -> bool:
    # Your code here
    pass


if __name__ == "__main__":
    assert car_pooling([[2, 1, 5], [3, 3, 7]], 4) is False
    assert car_pooling([[2, 1, 5], [3, 3, 7]], 5) is True
    assert car_pooling([[2, 1, 5], [3, 5, 7]], 3) is True
    assert car_pooling([[3, 2, 7], [3, 7, 9], [8, 3, 9]], 11) is True
    assert car_pooling([[9, 0, 1], [3, 3, 7]], 4) is False
    print("All tests passed!")

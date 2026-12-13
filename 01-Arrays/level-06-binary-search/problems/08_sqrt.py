"""
Problem: Sqrt(x)
Difficulty: Easy
Pattern: Binary search on the answer (integer sqrt)
LeetCode: https://leetcode.com/problems/sqrtx/

Given a non-negative integer x, return the integer part of sqrt(x).
(You may NOT use built-in Math.sqrt / ** 0.5.)

Example:
    x = 4  -> 2
    x = 8  -> 2   (sqrt(8) is ~2.828; truncate)
    x = 0  -> 0

Constraints:
    - 0 <= x <= 2^31 - 1

Hints:
    1. Binary search over k in [0, x]. Predicate: k*k <= x.
    2. Find the largest k where k*k <= x.
    3. Watch for overflow in other languages (Python has arbitrary ints).
    4. Edge cases: x == 0 and x == 1.
"""


def my_sqrt(x: int) -> int:
    # Your code here
    pass


if __name__ == "__main__":
    assert my_sqrt(4) == 2
    assert my_sqrt(8) == 2
    assert my_sqrt(0) == 0
    assert my_sqrt(1) == 1
    assert my_sqrt(2147395599) == 46339
    for n in range(0, 1000):
        assert my_sqrt(n) == int(n ** 0.5), n
    print("All tests passed!")

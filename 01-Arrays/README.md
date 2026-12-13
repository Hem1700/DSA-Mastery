# 01 — Arrays

The most important data structure in interviews. Period. Master this and you've unlocked 40% of every coding interview.

## Why arrays matter

An array is a contiguous block of memory with O(1) random access. That simple property unlocks a huge pattern library: two pointers, sliding window, prefix sums, in-place algorithms, sort-then-scan tricks. Almost every other data structure is built on top of arrays or solved with array techniques.

## The 10 levels

| Level | Focus | Pattern | Problems |
|-------|-------|---------|----------|
| 1 | **Basics** | Iteration, min/max, reversal, in-place | 10 |
| 2 | **Two Pointers** | Opposite ends, same direction | 10 |
| 3 | **Sliding Window** | Fixed and variable windows | 10 |
| 4 | **Prefix Sum** | Running totals, range queries, 2D prefix | 10 |
| 5 | **Sorting-based** | Sort + scan, Dutch flag, cyclic sort | 10 |
| 6 | **Binary Search** | Search, rotated arrays, boundaries, on the answer | 10 |
| 7 | **Intervals & Hashing** | Merge, overlap, dedupe, sweep | 10 |
| 8 | **Kadane & DP on arrays** | Max subarray family, knapsack | 10 |
| 9 | **Matrix (2D arrays)** | Traversal, rotation, DFS, in-place state | 10 |
| 10 | **Expert** | Monotonic stack/deque, merge-sort tricks, LIS | 10 |

**Total: 100 array problems covering every major pattern.**

## Recommended cadence

- **Fast track (2 weeks):** 1 level per day, ~1 hour per problem.
- **Deep mastery (6 weeks):** 1 level every 3-4 days. Redo problems from memory the next day.
- **Spaced repetition:** Mark hard problems. Redo them after 1 day, 3 days, 7 days, 21 days.

## The core patterns you will internalize

After finishing this folder you should be able to **look at an array problem and immediately know which pattern applies**:

1. "Find a pair/triple summing to X" → **Two pointers on sorted / hashmap**
2. "Longest/shortest subarray with property X" → **Sliding window**
3. "Sum of range / count of subarrays with sum K" → **Prefix sum**
4. "In-place rearrangement" → **Two pointers / cyclic**
5. "Sorted + something" → **Binary search**
6. "Overlapping ranges" → **Intervals (sort by start)**
7. "Max/min over all subarrays" → **Kadane or monotonic deque**
8. "Next greater/smaller element" → **Monotonic stack**
9. "K-th something" → **Heap / quickselect / binary search on answer**
10. "Rotate / spiral / in-place 2D" → **Layer-by-layer or transpose+reverse**

Pattern recognition is the actual skill. The code is easy once you see the pattern.

## Go

Start with `level-01-basics/`.

# Level 1 — Array Basics

**Goal:** Comfort with iteration, indexing, and in-place modification. If you can't do these in your sleep, don't move on.

## Concepts
- Iterating forward, backward, with index
- Tracking running state (min, max, sum, count)
- In-place vs new-array: avoid O(n) extra space when you don't need it
- Edge cases: empty array, single element, all-same elements

## Problems
1. `01_find_max_and_min.py` — Find both in one pass
2. `02_reverse_in_place.py` — Reverse without using a second array
3. `03_check_sorted.py` — Return True if non-decreasing
4. `04_remove_duplicates_sorted.py` — In-place, return new length
5. `05_rotate_array.py` — Rotate right by k steps, in-place
6. `06_contains_duplicate.py` — Hashset lookup
7. `07_single_number.py` — XOR trick, O(1) space
8. `08_missing_number.py` — Gauss sum or XOR
9. `09_plus_one.py` — Digit-by-digit carry
10. `10_second_largest.py` — Two running trackers; watch the "distinct" clause

## Pattern learned
**Single-pass stateful iteration + in-place two-pointer swaps.** Everything from here builds on these.

## When you're done
You should be able to solve any of these in under 5 minutes, from scratch, no googling. If not, redo.

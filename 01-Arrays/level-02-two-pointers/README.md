# Level 2 — Two Pointers

**Goal:** The most-tested array pattern after iteration. Two pointers = two indices moving through the array with a disciplined rule.

## Variants
- **Opposite ends** — pointers at `left=0`, `right=n-1`, move toward each other
- **Same direction (slow/fast)** — both start at 0, advance at different rates
- **Pointers in two arrays** — merge, intersection, difference

## When to reach for it
- "Find a pair summing to X in a sorted array"
- "Remove / move / dedupe elements in place"
- "Palindrome-like" checks
- "Merge two sorted inputs"

## Problems
1. `01_two_sum_sorted.py` — Two pointers from ends
2. `02_three_sum.py` — Sort, then fix one and two-pointer the rest
3. `03_container_most_water.py` — Classic greedy two-pointer
4. `04_move_zeroes.py` — Slow/fast in-place
5. `05_merge_sorted_arrays.py` — Merge nums1 and nums2 into nums1 in-place (back-to-front trick)

## Pattern learned
**Monotone pointer movement.** The pointer that doesn't contribute to the answer is the one you move. That one insight unlocks the entire family.

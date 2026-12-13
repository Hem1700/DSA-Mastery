# Level 7 — Intervals & Hashing

**Goal:** Interval problems are their own universe (sort by start, scan, merge). Hashing lets you make the impossible possible in O(n). This level fuses both.

## Interval toolkit
- **Sort by start** — turns "find overlaps" into "compare neighbors"
- **Line sweep** — walk a timeline of start/end events
- **Priority queue of end times** — for "how many rooms needed"

## Hashing toolkit
- Dedupe in O(n)
- Count frequencies
- "Have I seen this before?" queries
- Encode a complex key (tuple, sorted string, canonical form)

## Problems
1. `01_merge_intervals.py` — Sort + merge adjacent overlaps
2. `02_insert_interval.py` — Three phases: before, overlap, after
3. `03_meeting_rooms_ii.py` — Minimum rooms (heap or sweep)
4. `04_longest_consecutive_sequence.py` — O(n) using a set; the trick is where you start
5. `05_group_anagrams.py` — Canonical key (sorted string or count tuple)
6. `06_two_sum.py` — The foundational hashmap problem
7. `07_non_overlapping_intervals.py` — Sort by end, greedy keep
8. `08_arrows_balloons.py` — Classic sort-by-end greedy
9. `09_interval_list_intersections.py` — Two-pointer merge
10. `10_car_pooling.py` — Sweep line / diff array

## Pattern learned
**Preprocessing changes the problem.** Sort by start: overlap → neighbor check. Hash by canonical form: grouping → O(1) lookup. In both cases the hard work is finding the right key/order.

# DSA Mastery

A hands-on, level-by-level curriculum to take you from "I know Python lists" to "I can walk into any interview and crush the data-structures round."

Language: **Python 3** (DSA interview standard; concepts transfer to any language).

## How to use this

1. Pick a data structure folder in order (or jump if you already know the basics).
2. Open its `README.md` to see the 10-level roadmap.
3. Open `level-XX-.../README.md` to see the level's pattern, concepts, and problem list.
4. Each problem lives in `problems/NN_name.py`. Open it, read the prompt, try to solve it (don't peek).
5. When stuck: read the hints inside the file (progressive, from gentle nudge to spoiler).
6. When done or truly stuck: compare against `solutions/NN_name.py` which has optimal solution + complexity analysis.
7. Run the file directly: `python3 problems/01_find_max.py`. Each file has built-in test cases.

## The 11 Data Structures

| # | Folder | What it teaches |
|---|--------|-----------------|
| 1 | `01-Arrays` | Indexing, two pointers, sliding window, prefix sums, in-place tricks |
| 2 | `02-Strings` | Char manipulation, pattern matching, parsing, palindromes |
| 3 | `03-Linked-Lists` | Pointer manipulation, cycles, reversal, merge patterns |
| 4 | `04-Stacks` | LIFO, monotonic stacks, parsing, expression evaluation |
| 5 | `05-Queues` | FIFO, deques, monotonic queues, BFS prep |
| 6 | `06-Hash-Tables` | O(1) lookup, sets, frequency counting, design problems |
| 7 | `07-Trees` | Recursion, DFS/BFS, BST invariants, LCA, serialization |
| 8 | `08-Heaps` | Priority queues, top-K, median streams, scheduling |
| 9 | `09-Graphs` | Traversal, shortest path, topological sort, union-find |
| 10 | `10-Tries` | Prefix trees, autocomplete, word search, bit tries |
| 11 | `11-Advanced` | Segment trees, Fenwick trees, suffix arrays, LRU/LFU |

## Level philosophy (applies to every DS)

Each data structure has **10 levels**, easy to expert:

- **Levels 1-2** — Foundations. The data structure's basic operations. "Can you use it?"
- **Levels 3-4** — Core patterns. The 2-3 patterns that cover 60% of interviews.
- **Levels 5-6** — Combined patterns. Mixing this DS with others.
- **Levels 7-8** — Hard variants. Edge cases, trickier constraints, less-obvious insights.
- **Levels 9-10** — Expert / interview-killers. FAANG-level, multi-concept, "I need to think."

By the end you will have solved ~500 problems covering every major pattern an interviewer can throw at you.

## Progress tracking

Mark problems as you finish them. Options:
- Rename `problems/NN_name.py` to `problems/NN_name_DONE.py`
- Keep a `progress.md` file in each level folder
- Use git — commit when you finish each problem

## Setup

```bash
# No dependencies needed; just Python 3.9+.
python3 --version

# Run any problem file:
python3 01-Arrays/level-01-basics/problems/01_find_max.py
```

## A word on struggle

**Try every problem for at least 15 minutes before peeking at hints.** The struggle IS the learning. If you look at the solution before fighting with it, your brain doesn't encode the pattern. If you solve it in 15 seconds, it was too easy; move on. The sweet spot is 15-45 minutes of productive frustration followed by insight.

Good luck. See you on the other side.

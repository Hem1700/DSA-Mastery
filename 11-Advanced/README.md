# 11 — Advanced Data Structures

The structures that separate a strong candidate from a senior one. You do NOT need every one of these, but exposure to each keeps you from being stumped.

## The 10 levels

| Level | Focus | Example problems |
|-------|-------|------------------|
| 1 | **Union-Find** (deeper) | Path compression; rank; redundant connection II (directed); satisfiability of equality equations |
| 2 | **Segment Tree** (basics) | Range sum queries with updates; range min/max |
| 3 | **Segment Tree** (advanced) | Count of smaller numbers after self; range sum query - mutable; falling squares |
| 4 | **Fenwick Tree (BIT)** | Range sum queries; count inversions; reverse pairs |
| 5 | **LRU / LFU caches** | Design LRU (hashmap + doubly-linked list); design LFU |
| 6 | **Interval Tree / Sweep** | My calendar I, II, III; perfect rectangle; skyline (deeper) |
| 7 | **Suffix structures** | Suffix array basics; longest duplicate substring; longest common substring (via suffix arrays) |
| 8 | **String matching algorithms** | KMP (failure function); Rabin-Karp (rolling hash); Z-function |
| 9 | **Bitmask DP** | Travelling salesman (small n); shortest path visiting all nodes; number of ways to wear different hats |
| 10 | **Expert** | Mo's algorithm (offline range queries); heavy-light decomposition (concept); persistent data structures (concept); Link-Cut trees (concept) |

## Which to prioritize

If you're preparing for FAANG interviews specifically:
- **Must know:** Union-Find, LRU cache, Trie (from previous folder).
- **Worth learning:** Segment Tree, Fenwick Tree, KMP.
- **Nice to have:** Rolling hash, bitmask DP.
- **Overkill unless target is competitive programming:** suffix arrays, HLD, persistent structures.

## The meta-skill

These structures all have the same shape of insight: **reduce an apparently expensive operation (range query, nearest-with-property, etc.) to O(log n)** by maintaining a precomputed structure. Once you see that pattern, each specific structure becomes "a container for that idea with its own tradeoffs."

## Where to go from here

After this folder, re-run the earlier folders at the Expert level without looking at hints. Solve each in under 30 minutes. If you can, you're interview-ready.

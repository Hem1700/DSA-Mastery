# 09 — Graphs

The most expressive data structure: everything from maps to social networks to compilers is a graph. Learn five algorithms and 90% of graph interview problems collapse.

## The five algorithms to burn into memory
1. **DFS** (recursive and iterative)
2. **BFS** (for shortest path in unweighted)
3. **Dijkstra** (shortest path in weighted, non-negative)
4. **Topological sort** (for DAGs; Kahn's BFS or DFS-postorder)
5. **Union-Find** (for connectivity / Kruskal's MST)

## The 10 levels

| Level | Focus | Example problems |
|-------|-------|------------------|
| 1 | **Representation** | Adjacency list / matrix; convert; validate (count edges, find isolated) |
| 2 | **DFS basics** | Number of islands; flood fill; max area of island |
| 3 | **BFS basics** | Shortest path in binary matrix; walls and gates; rotting oranges |
| 4 | **Cycle detection** | Detect cycle in directed graph; detect in undirected; course schedule I |
| 5 | **Topological sort** | Course schedule II; alien dictionary; minimum height trees |
| 6 | **Union-Find** | Number of provinces; redundant connection; accounts merge; most stones removed |
| 7 | **Dijkstra** | Network delay time; cheapest flights within K stops (Bellman-Ford); path with minimum effort |
| 8 | **Advanced BFS** | Word ladder I/II; open the lock; shortest path visiting all nodes (BFS+bitmask) |
| 9 | **Bipartite & coloring** | Is graph bipartite; possible bipartition; evaluate division (weighted edges) |
| 10 | **Expert** | Critical connections (bridges, Tarjan); Kruskal's and Prim's MST; min cost to connect all points; reconstruct itinerary (Hierholzer's) |

## Mental model

Every graph problem is a pattern of:
*"From a starting set of nodes, explore reachable states until some condition is met, tracking visited to avoid cycles."*

The variables: **start set**, **neighbor function**, **visited check**, **terminal condition**, **order of exploration (DFS vs BFS vs priority)**.

Nail those five decisions and the code writes itself.

# 864. Shortest Path to Get All Keys

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Shortest Path &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-path-to-get-all-keys/)

## Problem

`@` is the start, `#` a wall, small letters are keys and capital letters their locks. A lock can only be entered with its key. Return the fewest steps to collect all keys, or -1.

**Example**
```
["@.a..","###.#","b.A.B"] → 8
["@..aA","..B#.","....b"] → 6
["@Aa"]                   → -1
```

**Constraints**
* `1 <= m, n <= 30`, 1 to 6 keys

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-orders-of-the-keys](v1-orders-of-the-keys/README.md) | Orders of the keys | `O(k! · m · n)` | `O(m · n)` | [▶ animation](v1-orders-of-the-keys/animation/index.html) |
| [v2-bfs-over-position-and-keys](v2-bfs-over-position-and-keys/README.md) | BFS over position and keys | `O(m · n · 2^k)` | `O(m · n · 2^k)` | [▶ animation](v2-bfs-over-position-and-keys/animation/index.html) |

# 2747. Count Zero Request Servers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-zero-request-servers/)

## Problem

`logs[i] = [server, time]` is a request. For each query time `q`, return how many of the servers `1 … n` received no request from `q - x` to `q` inclusive.

**Example**
```
n = 3, logs = [[1,3],[2,6],[1,5]], x = 5, queries = [10,11]      → [1,2]
n = 3, logs = [[2,4],[2,1],[1,2],[3,1]], x = 2, queries = [3,4]  → [0,1]
```

**Constraints**
* up to `10^5` servers, logs and queries

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-scan-all-logs-per-query](v1-scan-all-logs-per-query/README.md) | Scan all logs per query | `O(q · (l + n))` | `O(n)` | [▶ animation](v1-scan-all-logs-per-query/animation/index.html) |
| [v2-queries-in-order-of-time](v2-queries-in-order-of-time/README.md) | Queries in order of time | `O(l log l + q log q + n)` | `O(n + l + q)` | [▶ animation](v2-queries-in-order-of-time/animation/index.html) |

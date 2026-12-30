# 1834. Single-Threaded CPU

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/single-threaded-cpu/)

## Problem

`tasks[i] = [enqueueTime, processingTime]`. An idle CPU takes the available task with the shortest processing time (lowest index on ties) and finishes it without a break. Return the processing order.

**Example**
```
[[1,2],[2,4],[3,2],[4,1]]          → [0,2,3,1]
[[7,10],[7,12],[7,5],[7,4],[7,2]]  → [4,3,2,0,1]
```

**Constraints**
* `1 <= n <= 10^5`, times up to `10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-scan-all-tasks-each-time](v1-scan-all-tasks-each-time/README.md) | Scan all tasks each time | `O(n²)` | `O(n)` | [▶ animation](v1-scan-all-tasks-each-time/animation/index.html) |
| [v2-sort-by-arrival-heap-by-duration](v2-sort-by-arrival-heap-by-duration/README.md) | Sort by arrival, heap by duration | `O(n log n)` | `O(n)` | [▶ animation](v2-sort-by-arrival-heap-by-duration/animation/index.html) |

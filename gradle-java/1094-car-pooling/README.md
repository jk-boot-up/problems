# 1094. Car Pooling

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/car-pooling/)

## Problem

A car with `capacity` empty seats drives east only. `trips[i] = [passengers, from, to]` picks up passengers at `from` and drops them at
`to`. Return whether every trip can be served.

**Example**
```
trips = [[2,1,5],[3,3,7]], capacity = 4 → false
trips = [[2,1,5],[3,3,7]], capacity = 5 → true
```

**Constraints**
* `1 <= trips.length <= 1000`, `0 <= from < to <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-at-each-boarding](v1-count-at-each-boarding/README.md) | Count at each boarding | `O(n²)` | `O(1)` | [▶ animation](v1-count-at-each-boarding/animation/index.html) |
| [v2-heap-of-running-trips](v2-heap-of-running-trips/README.md) | Heap of running trips | `O(n log n)` | `O(n)` | [▶ animation](v2-heap-of-running-trips/animation/index.html) |
| [v3-difference-array-sweep](v3-difference-array-sweep/README.md) | Difference array sweep | `O(n + L)` | `O(L)` | [▶ animation](v3-difference-array-sweep/animation/index.html) |

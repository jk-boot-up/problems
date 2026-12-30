# 554. Brick Wall

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/brick-wall/)

## Problem

`wall[i]` lists the brick widths of row `i`; all rows have the same total width. A vertical line (not along the outer edges) crosses a brick unless it runs through the edge between two bricks. Return the fewest crossed bricks.

**Example**
```
[[1,2,2,1],[3,1,2],[1,3,2],[2,4],[3,1,2],[1,3,1,1]] → 2
[[1],[1],[1]]                                       → 3
```

**Constraints**
* up to `10^4` rows, `2 * 10^4` bricks

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-every-position](v1-test-every-position/README.md) | Test every position | `O(b²)` | `O(1)` | [▶ animation](v1-test-every-position/animation/index.html) |
| [v2-most-common-edge-position](v2-most-common-edge-position/README.md) | Most common edge position | `O(b)` | `O(b)` | [▶ animation](v2-most-common-edge-position/animation/index.html) |

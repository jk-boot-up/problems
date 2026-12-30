# 1046. Last Stone Weight

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/last-stone-weight/)

## Problem

Repeatedly smash the two heaviest stones `x <= y`: if equal, both vanish; otherwise a stone of weight `y - x` remains. Return the weight of
the last stone, or 0 if none remain.

**Example**
```
[2,7,4,1,8,1] → 1
```

**Constraints**
* `1 <= stones.length <= 30`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-again-each-time](v1-sort-again-each-time/README.md) | Sort again each time | `O(n² log n)` | `O(n)` | [▶ animation](v1-sort-again-each-time/animation/index.html) |
| [v2-max-heap-simulation](v2-max-heap-simulation/README.md) | Max-heap simulation | `O(n log n)` | `O(n)` | [▶ animation](v2-max-heap-simulation/animation/index.html) |

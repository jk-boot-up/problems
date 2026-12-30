# 1217. Minimum Cost to Move Chips to The Same Position

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-to-move-chips-to-the-same-position/)

## Problem

Moving a chip by 2 costs 0, moving it by 1 costs 1. Return the lowest cost to bring all chips to one position.

**Example**
```
[1,2,3]        → 1
[2,2,2,3,3]    → 2
[1,1000000000] → 1
```

**Constraints**
* `1 <= position.length <= 100`, positions up to `10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-each-position-as-target](v1-try-each-position-as-target/README.md) | Try each position as target | `O(n²)` | `O(1)` | [▶ animation](v1-try-each-position-as-target/animation/index.html) |
| [v2-count-odd-and-even](v2-count-odd-and-even/README.md) | Count odd and even | `O(n)` | `O(1)` | [▶ animation](v2-count-odd-and-even/animation/index.html) |

# 2751. Robot Collisions

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/robot-collisions/)

## Problem

Robots stand at different positions with a health value and a direction `L` or `R`; all move at the same speed. When two meet, the weaker one is removed and the other loses 1 health; equally strong ones are both removed. Return the health of the survivors in the original order.

**Example**
```
positions = [3,5,2,6], healths = [10,10,15,12], directions = "RLRL"  → [14]
positions = [1,2,5,6], healths = [10,10,11,11], directions = "RLRL" → []
```

**Constraints**
* `1 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-resolve-neighbours-again-and-again](v1-resolve-neighbours-again-and-again/README.md) | Resolve neighbours again and again | `O(n²)` | `O(n)` | [▶ animation](v1-resolve-neighbours-again-and-again/animation/index.html) |
| [v2-stack-of-robots-moving-right](v2-stack-of-robots-moving-right/README.md) | Stack of robots moving right | `O(n log n)` | `O(n)` | [▶ animation](v2-stack-of-robots-moving-right/animation/index.html) |

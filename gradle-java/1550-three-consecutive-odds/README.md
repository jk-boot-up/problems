# 1550. Three Consecutive Odds

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/three-consecutive-odds/)

## Problem

Return whether the array contains three consecutive odd numbers.

**Example**
```
[2,6,4,1]                → false
[1,2,34,3,4,5,7,23,12]   → true   (5, 7, 23)
```

**Constraints**
* up to `1000` numbers

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-each-group-of-three](v1-test-each-group-of-three/README.md) | Test each group of three | `O(n)` | `O(1)` | [▶ animation](v1-test-each-group-of-three/animation/index.html) |
| [v2-count-the-current-run](v2-count-the-current-run/README.md) | Count the current run | `O(n)` | `O(1)` | [▶ animation](v2-count-the-current-run/animation/index.html) |

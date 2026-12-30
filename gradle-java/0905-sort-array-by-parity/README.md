# 905. Sort Array By Parity

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sort-array-by-parity/)

## Problem

Move all even numbers of `nums` to the front, followed by all odd ones. Any order inside the two parts is accepted.

**Example**
```
[3,1,2,4] → [2,4,1,3] (or another valid order)
```

**Constraints**
* `1 <= nums.length <= 5000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-two-passes-into-a-new-array](v1-two-passes-into-a-new-array/README.md) | Two passes into a new array | `O(n)` | `O(n)` | [▶ animation](v1-two-passes-into-a-new-array/animation/index.html) |
| [v2-swap-even-numbers-forward](v2-swap-even-numbers-forward/README.md) | Swap even numbers forward | `O(n)` | `O(1)` | [▶ animation](v2-swap-even-numbers-forward/animation/index.html) |

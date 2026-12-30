# 605. Can Place Flowers

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/can-place-flowers/)

## Problem

A flowerbed is an array of `0` (empty) and `1` (planted); flowers may not be adjacent. Return `true` if `n` new flowers can be planted.

**Example**
```
flowerbed = [1,0,0,0,1], n = 1 → true
flowerbed = [1,0,0,0,1], n = 2 → false
```

**Constraints**
* `1 <= flowerbed.length <= 2 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-the-gaps](v1-count-the-gaps/README.md) | Count the gaps | `O(n)` | `O(1)` | [▶ animation](v1-count-the-gaps/animation/index.html) |
| [v2-greedy-left-to-right](v2-greedy-left-to-right/README.md) | Greedy left to right | `O(n)` | `O(1)` | [▶ animation](v2-greedy-left-to-right/animation/index.html) |

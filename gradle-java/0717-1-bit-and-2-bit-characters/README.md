# 717. 1-bit and 2-bit Characters

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/1-bit-and-2-bit-characters/)

## Problem

Characters are encoded as `0`, `10` or `11`. `bits` ends with 0. Return whether the last character must be the single `0`.

**Example**
```
[1,0,0]   → true
[1,1,1,0] → false
```

**Constraints**
* `1 <= bits.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-the-ones-at-the-end](v1-count-the-ones-at-the-end/README.md) | Count the ones at the end | `O(n)` | `O(1)` | [▶ animation](v1-count-the-ones-at-the-end/animation/index.html) |
| [v2-jump-over-the-characters](v2-jump-over-the-characters/README.md) | Jump over the characters | `O(n)` | `O(1)` | [▶ animation](v2-jump-over-the-characters/animation/index.html) |

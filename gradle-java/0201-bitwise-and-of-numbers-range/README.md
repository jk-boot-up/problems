# 201. Bitwise AND of Numbers Range

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/bitwise-and-of-numbers-range/)

## Problem

Return the bitwise AND of all integers in the inclusive range `[left, right]`.

**Example**
```
[5, 7] → 4,   [0, 0] → 0,   [1, 2147483647] → 0
```

**Constraints**
* `0 <= left <= right <= 2^31 - 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-combine-all-numbers](v1-combine-all-numbers/README.md) | Combine all numbers | `O(n)` | `O(1)` | [▶ animation](v1-combine-all-numbers/animation/index.html) |
| [v2-common-prefix-by-shifting](v2-common-prefix-by-shifting/README.md) | Common prefix by shifting | `O(1)` | `O(1)` | [▶ animation](v2-common-prefix-by-shifting/animation/index.html) |
| [v3-remove-the-lowest-ones](v3-remove-the-lowest-ones/README.md) | Remove the lowest ones | `O(1)` | `O(1)` | [▶ animation](v3-remove-the-lowest-ones/animation/index.html) |

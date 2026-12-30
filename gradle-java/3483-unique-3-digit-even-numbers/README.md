# 3483. Unique 3-Digit Even Numbers

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Enumeration &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/unique-3-digit-even-numbers/)

## Problem

Return how many different even three-digit numbers can be formed from the given digits. Each digit can be used as often as it occurs; no leading zero.

**Example**
```
[1,2,3,4] → 12
[0,2,2]   → 2   (202, 220)
[6,6,6]   → 1
```

**Constraints**
* `3` to `10` digits

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-choose-three-places](v1-choose-three-places/README.md) | Choose three places | `O(n³)` | `O(1)` | [▶ animation](v1-choose-three-places/animation/index.html) |
| [v2-test-all-even-numbers](v2-test-all-even-numbers/README.md) | Test all even numbers | `O(1)` | `O(1)` | [▶ animation](v2-test-all-even-numbers/animation/index.html) |

# 3480. Maximize Subarrays After Removing One Conflicting Pair

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Enumeration &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximize-subarrays-after-removing-one-conflicting-pair/)

## Problem

The array contains `1 … n`. Remove exactly one of the conflicting pairs; then count the non-empty subarrays that do not contain both numbers of any remaining pair. Return the largest possible count.

**Example**
```
n = 4, [[2,3],[1,4]]       → 9
n = 5, [[1,2],[2,5],[3,5]] → 12
```

**Constraints**
* `2 <= n <= 10^5`, up to `2n` pairs

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-remove-each-pair-and-count](v1-remove-each-pair-and-count/README.md) | Remove each pair and count | `O(p · (n + p))` | `O(n)` | [▶ animation](v1-remove-each-pair-and-count/animation/index.html) |
| [v2-the-two-strongest-limits](v2-the-two-strongest-limits/README.md) | The two strongest limits | `O(n + p)` | `O(n + p)` | [▶ animation](v2-the-two-strongest-limits/animation/index.html) |

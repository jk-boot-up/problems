# 564. Find the Closest Palindrome

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-closest-palindrome/)

## Problem

`n` is a number as a string. Return the closest palindrome that is not `n` itself; for equal distances, the smaller one.

**Example**
```
"123" → "121"
"1"   → "0"
```

**Constraints**
* up to `18` digits, `1 <= n < 10^18`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-walk-in-both-directions](v1-walk-in-both-directions/README.md) | Walk in both directions | `O(10^(d/2) · d)` | `O(1)` | [▶ animation](v1-walk-in-both-directions/animation/index.html) |
| [v2-five-candidates](v2-five-candidates/README.md) | Five candidates | `O(d)` | `O(d)` | [▶ animation](v2-five-candidates/animation/index.html) |

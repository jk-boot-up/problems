# 1291. Sequential Digits

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Enumeration &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sequential-digits/)

## Problem

A number has **sequential digits** if each digit is one more than the previous (like `1234`). Return all such numbers in `[low, high]`,
sorted.

**Example**
```
low = 100,  high = 300   → [123,234]
low = 1000, high = 13000 → [1234,2345,3456,4567,5678,6789,12345]
```

**Constraints**
* `10 <= low <= high <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-enumerate-by-length-and-start](v1-enumerate-by-length-and-start/README.md) | Enumerate by length and start | `O(1)` | `O(1)` | [▶ animation](v1-enumerate-by-length-and-start/animation/index.html) |
| [v2-queue-of-growing-numbers](v2-queue-of-growing-numbers/README.md) | Queue of growing numbers | `O(1)` | `O(1)` | [▶ animation](v2-queue-of-growing-numbers/animation/index.html) |

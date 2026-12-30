# 1944. Number of Visible People in a Queue

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-visible-people-in-a-queue/)

## Problem

People with distinct `heights` stand in a queue. Person `i` sees person `j > i` if everyone between them is shorter than both. Return how many people each one sees
to their right.

**Example**
```
[10,6,8,5,11,9] → [3,1,2,1,1,0]
[5,1,2,3,10]    → [4,1,1,1,0]
```

**Constraints**
* `1 <= n <= 10^5`, heights are distinct

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-look-right-from-everyone](v1-look-right-from-everyone/README.md) | Look right from everyone | `O(n²)` | `O(1)` | [▶ animation](v1-look-right-from-everyone/animation/index.html) |
| [v2-monotonic-stack-from-the-right](v2-monotonic-stack-from-the-right/README.md) | Monotonic stack from the right | `O(n)` | `O(n)` | [▶ animation](v2-monotonic-stack-from-the-right/animation/index.html) |

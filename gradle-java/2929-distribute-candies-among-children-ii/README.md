# 2929. Distribute Candies Among Children II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/distribute-candies-among-children-ii/)

## Problem

Return in how many ways `n` candies can be given to 3 children so that nobody gets more than `limit`.

**Example**
```
n = 5, limit = 2 → 3
n = 3, limit = 3 → 10
```

**Constraints**
* `1 <= n, limit <= 10^6`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-loop-over-the-first-child](v1-loop-over-the-first-child/README.md) | Loop over the first child | `O(min(n, limit))` | `O(1)` | [▶ animation](v1-loop-over-the-first-child/animation/index.html) |
| [v2-inclusion-and-exclusion](v2-inclusion-and-exclusion/README.md) | Inclusion and exclusion | `O(1)` | `O(1)` | [▶ animation](v2-inclusion-and-exclusion/animation/index.html) |

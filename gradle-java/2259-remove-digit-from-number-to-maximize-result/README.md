# 2259. Remove Digit From Number to Maximize Result

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-digit-from-number-to-maximize-result/)

## Problem

Remove exactly one occurrence of `digit` from `number` so that the result is as large as possible.

**Example**
```
"123", '3'  → "12"
"1231", '1' → "231"
"551", '5'  → "51"
```

**Constraints**
* `2 <= number.length <= 100`, digits 1 to 9

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-removals](v1-try-all-removals/README.md) | Try all removals | `O(n²)` | `O(n)` | [▶ animation](v1-try-all-removals/animation/index.html) |
| [v2-first-smaller-neighbour](v2-first-smaller-neighbour/README.md) | First smaller neighbour | `O(n)` | `O(n)` | [▶ animation](v2-first-smaller-neighbour/animation/index.html) |

# 1718. Construct the Lexicographically Largest Valid Sequence

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/construct-the-lexicographically-largest-valid-sequence/)

## Problem

Build a sequence from the numbers `1 … n`: 1 occurs once, every other number `i` occurs twice at the distance `i`. Return the lexicographically largest one.

**Example**
```
n = 3 → [3,1,2,3,2]
n = 5 → [5,3,1,4,3,5,2,4,2]
```

**Constraints**
* `1 <= n <= 20`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-generate-all-and-compare](v1-generate-all-and-compare/README.md) | Generate all and compare | `O((2n)^n)` | `O(n)` | [▶ animation](v1-generate-all-and-compare/animation/index.html) |
| [v2-largest-number-first](v2-largest-number-first/README.md) | Largest number first | `O(n!)` | `O(n)` | [▶ animation](v2-largest-number-first/animation/index.html) |

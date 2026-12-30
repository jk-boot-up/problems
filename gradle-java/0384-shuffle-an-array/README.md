# 384. Shuffle an Array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Randomized &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shuffle-an-array/)

## Problem

Implement `ShuffleArray`:

* `ShuffleArray(int[] nums)`
* `int[] reset()` — the original array.
* `int[] shuffle()` — a random permutation; all `n!` permutations equally likely.

**Example**
```
nums = [1,2,3]
shuffle() → e.g. [3,1,2], reset() → [1,2,3], shuffle() → e.g. [1,3,2]
```

**Constraints**
* `1 <= nums.length <= 50`, values unique

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-draw-from-a-list](v1-draw-from-a-list/README.md) | Draw from a list | `O(n²)` | `O(n)` | [▶ animation](v1-draw-from-a-list/animation/index.html) |
| [v2-fisher-yates-shuffle](v2-fisher-yates-shuffle/README.md) | Fisher–Yates shuffle | `O(n)` | `O(n)` | [▶ animation](v2-fisher-yates-shuffle/animation/index.html) |

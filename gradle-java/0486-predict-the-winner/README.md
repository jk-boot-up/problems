# 486. Predict the Winner

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/predict-the-winner/)

## Problem

Two players take turns taking a number from either end of `nums` and adding it to their score; both play as well as possible. Return whether player 1 wins or ties.

**Example**
```
[1,5,2]     → false
[1,5,233,7] → true
```

**Constraints**
* `1 <= nums.length <= 20`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-play-out-all-games](v1-play-out-all-games/README.md) | Play out all games | `O(2^n)` | `O(n)` | [▶ animation](v1-play-out-all-games/animation/index.html) |
| [v2-best-score-difference](v2-best-score-difference/README.md) | Best score difference | `O(n²)` | `O(n)` | [▶ animation](v2-best-score-difference/animation/index.html) |

# 2251. Number of Flowers in Full Bloom

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-flowers-in-full-bloom/)

## Problem

Flower `i` blooms from `start` to `end`, both inclusive. Person `j` arrives at time `people[j]`. Return for every person how many flowers are in bloom.

**Example**
```
[[1,6],[3,7],[9,12],[4,13]], people = [2,3,7,11] → [1,2,2,2]
[[1,10],[3,3]], people = [3,3,2]                 → [2,2,1]
```

**Constraints**
* up to `5 * 10^4` flowers and people, times up to `10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-check-every-flower-for-every-person](v1-check-every-flower-for-every-person/README.md) | Check every flower for every person | `O(n · p)` | `O(1)` | [▶ animation](v1-check-every-flower-for-every-person/animation/index.html) |
| [v2-difference-map](v2-difference-map/README.md) | Difference map | `O((n + p) log n)` | `O(n)` | [▶ animation](v2-difference-map/animation/index.html) |
| [v3-started-minus-ended](v3-started-minus-ended/README.md) | Started minus ended | `O((n + p) log n)` | `O(n)` | [▶ animation](v3-started-minus-ended/animation/index.html) |

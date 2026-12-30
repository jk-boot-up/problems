# 1431. Kids With the Greatest Number of Candies

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/)

## Problem

For each kid, return whether giving them all `extraCandies` would make their count at least the largest count among all kids.

**Example**
```
candies = [2,3,5,1,3], extraCandies = 3 → [true,true,true,false,true]
```

**Constraints**
* `2 <= n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-with-every-other-kid](v1-compare-with-every-other-kid/README.md) | Compare with every other kid | `O(n²)` | `O(1)` | [▶ animation](v1-compare-with-every-other-kid/animation/index.html) |
| [v2-compare-with-the-maximum](v2-compare-with-the-maximum/README.md) | Compare with the maximum | `O(n)` | `O(1)` | [▶ animation](v2-compare-with-the-maximum/animation/index.html) |

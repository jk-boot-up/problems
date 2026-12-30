# 2086. Minimum Number of Food Buckets to Feed the Hamsters

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/)

## Problem

In a row, `H` is a hamster and `.` an empty place where a food bucket may stand. A hamster is fed if a bucket stands directly next to it. Return the fewest buckets that feed all, or -1.

**Example**
```
"H..H"  → 2
".H.H." → 1
".HHH." → -1
```

**Constraints**
* `1 <= hamsters.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-patterns](v1-count-patterns/README.md) | Count patterns | `O(n)` | `O(n)` | [▶ animation](v1-count-patterns/animation/index.html) |
| [v2-prefer-the-bucket-on-the-right](v2-prefer-the-bucket-on-the-right/README.md) | Prefer the bucket on the right | `O(n)` | `O(1)` | [▶ animation](v2-prefer-the-bucket-on-the-right/animation/index.html) |

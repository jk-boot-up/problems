# 2094. Finding 3-Digit Even Numbers

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Enumeration &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/finding-3-digit-even-numbers/)

## Problem

Choose three of the given digits and join them in any order. Return all different even numbers without a leading zero, in ascending order.

**Example**
```
[2,1,3,0]   → [102,120,130,132,210,230,302,310,312,320]
[2,2,8,8,2] → [222,228,282,288,822,828,882]
[3,7,5]     → []
```

**Constraints**
* `3 <= digits.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-combine-all-triples](v1-combine-all-triples/README.md) | Combine all triples | `O(n³)` | `O(1)` | [▶ animation](v1-combine-all-triples/animation/index.html) |
| [v2-test-all-even-numbers](v2-test-all-even-numbers/README.md) | Test all even numbers | `O(n)` | `O(1)` | [▶ animation](v2-test-all-even-numbers/animation/index.html) |

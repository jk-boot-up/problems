# 696. Count Binary Substrings

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-binary-substrings/)

## Problem

Count the substrings of a binary string `s` that have equally many 0s and 1s with all 0s together and all 1s together. Repeated substrings count each time.

**Example**
```
"00110011" → 6   (0011, 01, 1100, 10, 0011, 01)
"10101"    → 4
```

**Constraints**
* `1 <= s.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-expand-around-every-border](v1-expand-around-every-border/README.md) | Expand around every border | `O(n)` | `O(1)` | [▶ animation](v1-expand-around-every-border/animation/index.html) |
| [v2-compare-neighbouring-runs](v2-compare-neighbouring-runs/README.md) | Compare neighbouring runs | `O(n)` | `O(1)` | [▶ animation](v2-compare-neighbouring-runs/animation/index.html) |

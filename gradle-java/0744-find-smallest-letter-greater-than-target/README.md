# 744. Find Smallest Letter Greater Than Target

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-smallest-letter-greater-than-target/)

## Problem

`letters` is sorted (non-decreasing) and contains at least two different letters. Return the smallest letter strictly greater than `target`,
or `letters[0]` if none is.

**Example**
```
letters = [c,f,j], target = a → c;  target = c → f;  letters = [x,x,y,y], target = z → x
```

**Constraints**
* `2 <= letters.length <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-linear-search](v1-linear-search/README.md) | Linear search | `O(n)` | `O(1)` | [▶ animation](v1-linear-search/animation/index.html) |
| [v2-upper-bound-binary-search](v2-upper-bound-binary-search/README.md) | Upper-bound binary search | `O(log n)` | `O(1)` | [▶ animation](v2-upper-bound-binary-search/animation/index.html) |

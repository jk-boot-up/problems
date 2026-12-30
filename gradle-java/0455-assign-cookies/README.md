# 455. Assign Cookies

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/assign-cookies/)

## Problem

Child `i` is content with a cookie of size at least `g[i]`. Cookie `j` has size `s[j]`. Each child gets at most one cookie. Return the
maximum number of content children.

**Example**
```
g = [1,2,3], s = [1,1]   → 1
g = [1,2],   s = [1,2,3] → 2
```

**Constraints**
* `1 <= g.length <= 3 * 10^4`, `0 <= s.length <= 3 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-smallest-fitting-cookie-by-search](v1-smallest-fitting-cookie-by-search/README.md) | Smallest fitting cookie by search | `O(n · m)` | `O(m)` | [▶ animation](v1-smallest-fitting-cookie-by-search/animation/index.html) |
| [v2-sort-and-two-pointers](v2-sort-and-two-pointers/README.md) | Sort and two pointers | `O(n log n + m log m)` | `O(1)` | [▶ animation](v2-sort-and-two-pointers/animation/index.html) |

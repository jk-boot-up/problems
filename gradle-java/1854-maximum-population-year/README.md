# 1854. Maximum Population Year

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-population-year/)

## Problem

`logs[i] = [birth, death]`; a person counts from the year of birth up to the year before death. Return the earliest year with the largest population.

**Example**
```
[[1993,1999],[2000,2010]]             → 1993
[[1950,1961],[1960,1971],[1970,1981]] → 1960
```

**Constraints**
* `1 <= logs.length <= 100`, years 1950 to 2050

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-for-each-birth-year](v1-count-for-each-birth-year/README.md) | Count for each birth year | `O(n²)` | `O(1)` | [▶ animation](v1-count-for-each-birth-year/animation/index.html) |
| [v2-births-and-deaths-per-year](v2-births-and-deaths-per-year/README.md) | Births and deaths per year | `O(n)` | `O(1)` | [▶ animation](v2-births-and-deaths-per-year/animation/index.html) |

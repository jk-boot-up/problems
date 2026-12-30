# 3499. Maximize Active Section with Trade I

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Enumeration &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximize-active-section-with-trade-i/)

## Problem

`1` is an active section. One trade first turns a block of ones that is surrounded by zeros into zeros, then a block of zeros that is surrounded by ones into ones. For the borders, imagine an additional `1` at both ends. Return the largest number of active sections after at most one trade.

**Example**
```
"01"      → 1
"0100"    → 4
"1000100" → 7
"01010"   → 4
```

**Constraints**
* `1 <= s.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-list-of-all-blocks](v1-list-of-all-blocks/README.md) | List of all blocks | `O(n)` | `O(n)` | [▶ animation](v1-list-of-all-blocks/animation/index.html) |
| [v2-two-neighbouring-gaps](v2-two-neighbouring-gaps/README.md) | Two neighbouring gaps | `O(n)` | `O(1)` | [▶ animation](v2-two-neighbouring-gaps/animation/index.html) |

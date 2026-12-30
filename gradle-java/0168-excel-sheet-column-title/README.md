# 168. Excel Sheet Column Title

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/excel-sheet-column-title/)

## Problem

Given a positive integer `columnNumber`, return its column title as it appears in a spreadsheet: `1 → A`, `26 → Z`, `27 → AA`,
`28 → AB`, …

**Example**
```
1   → "A"
28  → "AB"
701 → "ZY"
```

**Constraints**
* `1 <= columnNumber <= 2^31 - 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-length-first](v1-length-first/README.md) | Length first | `O(log n)` | `O(1)` | [▶ animation](v1-length-first/animation/index.html) |
| [v2-bijective-base-26](v2-bijective-base-26/README.md) | Bijective base-26 | `O(log₂₆ n)` | `O(1)` | [▶ animation](v2-bijective-base-26/animation/index.html) |

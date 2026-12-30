# 386. Lexicographical Numbers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/lexicographical-numbers/)

## Problem

Return the numbers `1..n` sorted in **lexicographical** (dictionary) order, in O(n) time and O(1) extra space.

**Example**
```
n = 13 → [1,10,11,12,13,2,3,4,5,6,7,8,9]
n = 2  → [1,2]
```

**Constraints**
* `1 <= n <= 5 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-as-texts](v1-sort-as-texts/README.md) | Sort as texts | `O(n log n · log n)` | `O(n)` | [▶ animation](v1-sort-as-texts/animation/index.html) |
| [v2-recursion-over-the-digits](v2-recursion-over-the-digits/README.md) | Recursion over the digits | `O(n)` | `O(log n)` | [▶ animation](v2-recursion-over-the-digits/animation/index.html) |
| [v3-iterative-pre-order-walk](v3-iterative-pre-order-walk/README.md) | Iterative pre-order walk | `O(n)` | `O(1)` | [▶ animation](v3-iterative-pre-order-walk/animation/index.html) |

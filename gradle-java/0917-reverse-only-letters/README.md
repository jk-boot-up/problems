# 917. Reverse Only Letters

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-only-letters/)

## Problem

Reverse the letters of `s`; all other characters keep their places.

**Example**
```
"ab-cd"                → "dc-ba"
"a-bC-dEf-ghIj"        → "j-Ih-gfE-dCba"
"Test1ng-Leet=code-Q!" → "Qedo1ct-eeLg=ntse-T!"
```

**Constraints**
* `1 <= s.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-stack-of-letters](v1-stack-of-letters/README.md) | Stack of letters | `O(n)` | `O(n)` | [▶ animation](v1-stack-of-letters/animation/index.html) |
| [v2-swap-from-both-ends](v2-swap-from-both-ends/README.md) | Swap from both ends | `O(n)` | `O(n)` | [▶ animation](v2-swap-from-both-ends/animation/index.html) |

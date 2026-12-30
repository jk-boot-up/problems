# 726. Number of Atoms

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-atoms/)

## Problem

Count the atoms in a chemical formula with element names (capital letter plus small letters), numbers and nested parentheses. Return the names in alphabetical order, each followed by its count if it is above 1.

**Example**
```
"H2O"           → "H2O"
"Mg(OH)2"       → "H2MgO2"
"K4(ON(SO3)2)2" → "K4N2O14S4"
```

**Constraints**
* `1 <= formula.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursive-descent](v1-recursive-descent/README.md) | Recursive descent | `O(n²)` | `O(n)` | [▶ animation](v1-recursive-descent/animation/index.html) |
| [v2-read-from-right-to-left](v2-read-from-right-to-left/README.md) | Read from right to left | `O(n log n)` | `O(n)` | [▶ animation](v2-read-from-right-to-left/animation/index.html) |

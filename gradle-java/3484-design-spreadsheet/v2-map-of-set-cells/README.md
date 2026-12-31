# 3484. Design Spreadsheet — v2: Map of set cells

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-spreadsheet/)

## Problem

A sheet has columns `A` to `Z` and rows `1` to `rows`. `setCell("B2", v)` stores a value, `resetCell("B2")` sets it to 0, and `getValue("=X+Y")` returns the sum of two operands, each a cell or a non-negative number.

**Example**
```
getValue("=5+7") → 12
setCell("A1", 10), getValue("=A1+6") → 16
setCell("B2", 15), getValue("=A1+B2") → 25
resetCell("A1"), getValue("=A1+B2") → 15
```

**Constraints**
* `1 <= rows <= 1000`, up to `10^4` calls

## Approach: Map of set cells

> Only cells with a value are stored; missing ones count as 0.

**Hash map by name.** The cell name is the key. For a formula, split at `+` and evaluate both operands: a capital letter at the start means a cell, otherwise parse the number.

* Time: **O(1)** — per call; the names and numbers are short.
* Space: **O(c)** — `c` cells that have been set.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3484/v2/Spreadsheet.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3484/v2/SpreadsheetTest.java` | JUnit 6 tests |
| `animation/index.html` | Animated walkthrough with spoken narration |
| `HOW_TO_RUN.md`, `.html`, `.pdf` | How to run this project, step by step |

## Build and test

Step-by-step guide: [Markdown](HOW_TO_RUN.md), [HTML](HOW_TO_RUN.html) or [PDF](HOW_TO_RUN.pdf).

This folder is a standalone Gradle 9.8.2 project. Only a JDK is needed to start Gradle; JDK 25 is downloaded
automatically if it is missing.

```bash
./gradlew test
```

## Animation

Open [`animation/index.html`](animation/index.html) in a browser. It has three tabs:

* **Problem:** the statement and the key idea.
* **Walkthrough:** pick a scenario and press **Play**. Each step is animated and read aloud by your browser's speech
  engine (use the 🔊 *Narration* button to turn the voice on or off; Amy reads unless you choose another voice from the list). Keys: space = play/pause, ← / → = step, 1–9 = scenario.
* **Complexity:** time and space cost, plotted against the common growth curves, and compared with the other approaches.

Switch between Light, Medium and Dark themes in the header.

## Other approaches

* [v1-two-dimensional-array](../v1-two-dimensional-array/README.md): Two-dimensional array (`O(1)` time, `O(26 · rows)` space)

# 668. Kth Smallest Number in Multiplication Table — v1: Merge the rows

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/kth-smallest-number-in-multiplication-table/)

## Problem

The table has `m` rows and `n` columns with `table[i][j] = i · j`, counted from 1. Return the `k`-th smallest entry.

**Example**
```
m = 3, n = 3, k = 5 → 3   (1, 2, 2, 3, 3, 4, 6, 6, 9)
m = 2, n = 3, k = 6 → 6
```

**Constraints**
* `1 <= m, n <= 3 * 10^4`, `1 <= k <= m · n`

## Approach: Merge the rows

> Every row is sorted; a heap always gives the smallest next entry.

**k-way merge.** Start with the first entry of each row. After taking `i · j`, insert the next entry of the row, `i · (j + 1)`. With up to 900 million entries, this is too slow for the largest inputs.

* Time: **O(k log m)** — one heap operation per entry.
* Space: **O(m)** — one entry per row.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0668/v1/MultiplicationTable.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0668/v1/MultiplicationTableTest.java` | JUnit 6 tests |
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

* [v2-search-the-value](../v2-search-the-value/README.md): Search the value (`O(m log(m · n))` time, `O(1)` space)

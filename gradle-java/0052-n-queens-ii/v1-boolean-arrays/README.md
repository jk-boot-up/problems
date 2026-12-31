# 52. N-Queens II — v1: Boolean arrays

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/n-queens-ii/)

## Problem

Place `n` queens on an `n × n` chessboard so that no two attack each other (no shared row, column or diagonal). Return the number of
distinct solutions.

**Example**
```
Input:  n = 4
Output: 2
```

**Constraints**
* `1 <= n <= 9`

## Approach: Boolean arrays

> Same row-by-row search, tracking attacked columns and diagonals in boolean arrays.

**Three boolean arrays.** `col[c]`, `d1[r + c]` and `d2[r - c + n - 1]` mark attacked columns and diagonals.

* Time: **O(n!)** — same search tree as the bitmask version, with slightly more work per step.
* Space: **O(n)** — the arrays and recursion.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0052/v1/NQueensII.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0052/v1/NQueensIITest.java` | JUnit 6 tests |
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

* [v2-bitmask-backtracking](../v2-bitmask-backtracking/README.md): Bitmask backtracking (`O(n!)` time, `O(n)` space)

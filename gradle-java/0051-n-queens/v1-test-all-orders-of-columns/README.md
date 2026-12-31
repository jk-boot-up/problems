# 51. N-Queens — v1: Test all orders of columns

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/n-queens/)

## Problem

Return all distinct solutions to the `n`-queens puzzle as boards of strings, where `'Q'` is a queen and `'.'` an empty square.

**Example**
```
n = 4 → [[".Q..","...Q","Q...","..Q."], ["..Q.","Q...","...Q",".Q.."]]
```

**Constraints**
* `1 <= n <= 9`

## Approach: Test all orders of columns

> Each row gets a different column; test the diagonals at the end.

**Brute force over permutations.** Different columns are ensured from the start. Only complete boards are tested: two queens share a diagonal if their distance in rows equals their distance in columns. Most orders have a conflict in the first rows already, but this is noticed late.

* Time: **O(n! · n²)** — all orders, each with a comparison of all pairs.
* Space: **O(n)** — one order, besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0051/v1/NQueens.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0051/v1/NQueensTest.java` | JUnit 6 tests |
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

* [v2-backtracking-with-attack-sets](../v2-backtracking-with-attack-sets/README.md): Backtracking with attack sets (`O(n!)` time, `O(n)` space)

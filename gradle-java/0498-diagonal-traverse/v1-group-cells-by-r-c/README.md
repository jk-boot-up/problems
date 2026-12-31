# 498. Diagonal Traverse — v1: Group cells by r + c

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/diagonal-traverse/)

## Problem

Return all elements of an `m x n` matrix in diagonal order: start at the top-left, go up-right along the first diagonal, down-left along the next, and so on.

**Example**
```
[[1,2,3],[4,5,6],[7,8,9]] → [1,2,4,7,5,3,6,8,9]
[[1,2],[3,4]]             → [1,2,3,4]
```

**Constraints**
* `1 <= m * n <= 10^4`

## Approach: Group cells by r + c

> Read the matrix row by row into one list per diagonal, then reverse every second list.

**Buckets.** Row by row reading fills each bucket from top to bottom. That is right for the downward diagonals; the even ones are reversed.

* Time: **O(m · n)** — each cell twice.
* Space: **O(m · n)** — the buckets.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0498/v1/DiagonalTraverse.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0498/v1/DiagonalTraverseTest.java` | JUnit 6 tests |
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

* [v2-walk-diagonal-by-diagonal](../v2-walk-diagonal-by-diagonal/README.md): Walk diagonal by diagonal (`O(m · n)` time, `O(1)` space)

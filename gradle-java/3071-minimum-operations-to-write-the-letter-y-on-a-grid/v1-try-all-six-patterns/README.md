# 3071. Minimum Operations to Write the Letter Y on a Grid — v1: Try all six patterns

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-operations-to-write-the-letter-y-on-a-grid/)

## Problem

In an `n × n` grid (`n` odd) with values 0, 1, 2, the letter Y consists of the two diagonals from the upper corners to the centre and the vertical line from the centre down. All Y cells must be equal, all other cells must be equal, and both values must differ. Return the smallest number of changed cells.

**Example**
```
[[1,2,2],[1,1,0],[0,1,0]]                                   → 3
[[0,1,0,1,0],[2,1,0,1,2],[2,2,2,0,1],[2,2,2,2,2],[2,1,2,2,2]] → 12
```

**Constraints**
* `3 <= n <= 49`

## Approach: Try all six patterns

> Compare the grid with each possible picture.

**Brute force.** There are only six pictures: three values for the Y, two for the rest. Count the differing cells for each of them.

* Time: **O(n²)** — six passes over the grid.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3071/v1/WriteLetterY.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3071/v1/WriteLetterYTest.java` | JUnit 6 tests |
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

* [v2-count-values-inside-and-outside](../v2-count-values-inside-and-outside/README.md): Count values inside and outside (`O(n²)` time, `O(1)` space)

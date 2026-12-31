# 1351. Count Negative Numbers in a Sorted Matrix — v1: Binary search in each row

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-negative-numbers-in-a-sorted-matrix/)

## Problem

A matrix is sorted in **non-increasing** order along every row and every column. Count its negative numbers.

**Example**
```
[[4,3,2,-1],[3,2,1,-1],[1,1,-1,-2],[-1,-1,-2,-3]] → 8
[[3,2],[1,0]] → 0
```

**Constraints**
* `1 <= m, n <= 100`

## Approach: Binary search in each row

> Find the first negative number of every row.

**Sorted rows.** Every row decreases, so all numbers behind the first negative one are negative, too. This does not use that the columns are sorted as well.

* Time: **O(m · log n)** — one search per row; the chart shows the next larger class.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1351/v1/CountNegatives.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1351/v1/CountNegativesTest.java` | JUnit 6 tests |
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

* [v2-staircase-walk](../v2-staircase-walk/README.md): Staircase walk (`O(m + n)` time, `O(1)` space)

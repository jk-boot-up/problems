# 835. Image Overlap — v3: Rows as bitmasks

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/image-overlap/)

## Problem

Two binary images have the size `n × n`. Move one of them by any number of cells in both directions, without rotating it; ones that leave the image disappear. Return the largest number of places where both images have a 1.

**Example**
```
[[1,1,0],[0,1,0],[0,1,0]], [[0,0,0],[0,1,1],[0,0,1]] → 3
[[0]], [[0]] → 0
```

**Constraints**
* `1 <= n <= 30`

## Approach: Rows as bitmasks

> Store each row as an integer; shifting and comparing a whole row then takes one step.

**Bit parallel.** There are `(2n - 1)²` translations. For each one, shift all rows of the first image by `dx` bits, take the row that is `dy` places away, and count the common ones with AND and `bitCount`. The mask removes bits that leave the image.

* Time: **O(n³)** — `4n²` translations with `n` rows; a row fits into one `int`.
* Space: **O(n)** — one integer per row.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0835/v3/ImageOverlap.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0835/v3/ImageOverlapTest.java` | JUnit 6 tests |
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

* [v1-move-cell-by-cell](../v1-move-cell-by-cell/README.md): Move cell by cell (`O(n⁴)` time, `O(1)` space)
* [v2-count-the-difference-vectors](../v2-count-the-difference-vectors/README.md): Count the difference vectors (`O(n² + k₁ · k₂)` time, `O(n²)` space)

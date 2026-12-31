# 827. Making A Large Island — v1: Flip each zero and flood

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/making-a-large-island/)

## Problem

In an `n x n` grid of 0s and 1s you may change at most one `0` to `1`. Return the size of the largest island (4-directional) you can get.

**Example**
```
[[1,0],[0,1]] → 3
[[1,1],[1,0]] → 4
[[1,1],[1,1]] → 4
```

**Constraints**
* `1 <= n <= 500`

## Approach: Flip each zero and flood

> For every 0, set it to 1 and measure the island that contains it from scratch.

**Brute force.** Flipping a cell only changes the island that contains it, so flood from the flipped cell and count. Repeat for every zero.

* Time: **O(n^4)** — up to n² floods of up to n² cells.
* Space: **O(n²)** — visited marks.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0827/v1/MakingALargeIsland.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0827/v1/MakingALargeIslandTest.java` | JUnit 6 tests |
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

* [v2-label-islands-then-test-each-zero](../v2-label-islands-then-test-each-zero/README.md): Label islands, then test each zero (`O(n²)` time, `O(n²)` space)

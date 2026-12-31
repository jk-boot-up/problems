# 427. Construct Quad-Tree — v1: Test each square first

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Divide & Conquer &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/construct-quad-tree/)

## Problem

Given an `n × n` grid of `0`s and `1`s (`n` a power of two), build its **quad tree**. Each node has `val`, `isLeaf` and four children
(`topLeft`, `topRight`, `bottomLeft`, `bottomRight`). A uniform region is a leaf whose `val` is that value; any other region is an
internal node (its `val` may be anything) whose four children represent its four equal quadrants.

**Example**
```
Input:  grid = [[0,1],[1,0]]
Output: an internal node with four leaves 0, 1, 1, 0
```

**Constraints**
* `n == 2^x` with `0 <= x <= 6`

## Approach: Test each square first

> Read the whole square; divide it only if it contains both values.

**From large to small.** A square with equal cells becomes a leaf at once. Otherwise, split it into four quarters. The cells of a mixed square are read again on each deeper level.

* Time: **O(n² log n)** — each of the `log n` levels reads up to `n²` cells.
* Space: **O(log n)** — recursion depth, besides the tree.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0427/v1/ConstructQuadTree.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0427/v1/ConstructQuadTreeTest.java` | JUnit 6 tests |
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

* [v2-recursive-quadrants](../v2-recursive-quadrants/README.md): Recursive quadrants (`O(n²)` time, `O(log n)` space)

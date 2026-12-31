# 130. Surrounded Regions — v1: Test each region

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/surrounded-regions/)

## Problem

Given an `m × n` board of `'X'` and `'O'`, capture every region of `'O'` that is **completely surrounded** by `'X'` (connected
horizontally or vertically) by flipping it to `'X'`. Regions touching the border are not surrounded.

**Example**
```
Input:          Output:
X X X X         X X X X
X O O X         X X X X
X X O X         X X X X
X O X X         X O X X
```

**Constraints**
* `1 <= m, n <= 200`

## Approach: Test each region

> Collect a region completely, and capture it if it never touched the border.

**One search per region.** A breadth-first search collects the cells of a region and notes whether one of them is on the border. The decision is possible only after the whole region is known. Marks avoid a second visit.

* Time: **O(m · n)** — each cell is collected at most once.
* Space: **O(m · n)** — marks and one region.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0130/v1/SurroundedRegions.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0130/v1/SurroundedRegionsTest.java` | JUnit 6 tests |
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

* [v2-flood-fill-from-the-border](../v2-flood-fill-from-the-border/README.md): Flood fill from the border (`O(m·n)` time, `O(m·n)` space)

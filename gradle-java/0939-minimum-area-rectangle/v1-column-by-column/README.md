# 939. Minimum Area Rectangle — v1: Column by column

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-area-rectangle/)

## Problem

Return the smallest area of a rectangle with sides parallel to the axes whose four corners are in `points`, or 0 if there is none.

**Example**
```
[[1,1],[1,3],[3,1],[3,3],[2,2]]       → 4
[[1,1],[1,3],[3,1],[3,3],[4,1],[4,3]] → 2
```

**Constraints**
* up to `500` points, `0 <= x, y <= 4 * 10^4`

## Approach: Column by column

> For each pair of heights in a column, remember the last column that had the same pair.

**Vertical sides.** Sort the points by x, then y. In every column, each pair of heights is a possible right side. If the same pair occurred before, the nearest earlier column gives the smallest rectangle for it.

* Time: **O(n²)** — pairs inside the columns, plus sorting.
* Space: **O(n²)** — the stored pairs in the worst case.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0939/v1/MinimumAreaRectangle.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0939/v1/MinimumAreaRectangleTest.java` | JUnit 6 tests |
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

* [v2-two-points-as-a-diagonal](../v2-two-points-as-a-diagonal/README.md): Two points as a diagonal (`O(n²)` time, `O(n)` space)

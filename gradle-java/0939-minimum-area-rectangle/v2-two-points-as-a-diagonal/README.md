# 939. Minimum Area Rectangle — v2: Two points as a diagonal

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

## Approach: Two points as a diagonal

> Two points with different x and y fix a rectangle; look up the other two corners in a set.

**Diagonals.** Store all points in a hash set as one number. For each pair that differs in both coordinates, the missing corners are `(x1, y2)` and `(x2, y1)`. If both exist, compare the area.

* Time: **O(n²)** — all pairs, with two lookups each.
* Space: **O(n)** — the set.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0939/v2/MinimumAreaRectangle.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0939/v2/MinimumAreaRectangleTest.java` | JUnit 6 tests |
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

* [v1-column-by-column](../v1-column-by-column/README.md): Column by column (`O(n²)` time, `O(n²)` space)

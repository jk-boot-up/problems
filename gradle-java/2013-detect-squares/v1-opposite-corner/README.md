# 2013. Detect Squares — v1: Opposite corner

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/detect-squares/)

## Problem

`add(point)` adds a point; equal points count several times. `count(point)` returns in how many ways three added points form a square with the given point whose sides are parallel to the axes and longer than 0.

**Example**
```
add (3,10), (11,2), (3,2): count(11,10) → 1, count(14,8) → 0
add (11,2): count(11,10) → 2
```

**Constraints**
* coordinates from 0 to 1000, up to `3000` calls

## Approach: Opposite corner

> Try every added point as the opposite corner of the square.

**Diagonals.** A point `(a, b)` lies opposite if `|a - x| = |b - y| > 0`. The other two corners are then `(a, y)` and `(x, b)`. Equal points are stored several times in the list, so only the counts of these two are multiplied.

* Time: **O(p)** — per `count` for `p` added points; `add` takes O(1).
* Space: **O(p)** — the list and the counts.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2013/v1/DetectSquares.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2013/v1/DetectSquaresTest.java` | JUnit 6 tests |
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

* [v2-partners-in-the-same-column](../v2-partners-in-the-same-column/README.md): Partners in the same column (`O(C)` time, `O(C²)` space)

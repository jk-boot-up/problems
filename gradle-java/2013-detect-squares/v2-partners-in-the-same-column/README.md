# 2013. Detect Squares — v2: Partners in the same column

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

## Approach: Partners in the same column

> A second corner with the same x fixes the side length; then only two squares are possible.

**Walk along the column.** A table counts the points at each place. For every `y2` in the column of the query, the side is `|y2 - y|`. The two other corners lie to the left or to the right by that distance; multiply the three counts.

* Time: **O(C)** — per `count`, with `C = 1001` places in the column; `add` takes O(1).
* Space: **O(C²)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2013/v2/DetectSquares.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2013/v2/DetectSquaresTest.java` | JUnit 6 tests |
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

* [v1-opposite-corner](../v1-opposite-corner/README.md): Opposite corner (`O(p)` time, `O(p)` space)

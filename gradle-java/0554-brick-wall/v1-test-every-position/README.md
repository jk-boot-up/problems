# 554. Brick Wall — v1: Test every position

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/brick-wall/)

## Problem

`wall[i]` lists the brick widths of row `i`; all rows have the same total width. A vertical line (not along the outer edges) crosses a brick unless it runs through the edge between two bricks. Return the fewest crossed bricks.

**Example**
```
[[1,2,2,1],[3,1,2],[1,3,2],[2,4],[3,1,2],[1,3,1,1]] → 2
[[1],[1],[1]]                                       → 3
```

**Constraints**
* up to `10^4` rows, `2 * 10^4` bricks

## Approach: Test every position

> For each unit of the width, count the rows without an edge there.

**Brute force.** For each possible position, walk through each row to see whether an edge lies exactly there. Only usable for small widths; positions without any edge need no test, so candidates are taken from the rows themselves.

* Time: **O(b²)** — each of `b` edges is compared with all bricks.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0554/v1/BrickWall.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0554/v1/BrickWallTest.java` | JUnit 6 tests |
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

* [v2-most-common-edge-position](../v2-most-common-edge-position/README.md): Most common edge position (`O(b)` time, `O(b)` space)

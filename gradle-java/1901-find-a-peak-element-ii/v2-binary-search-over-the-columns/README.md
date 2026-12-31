# 1901. Find a Peak Element II — v2: Binary search over the columns

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-a-peak-element-ii/)

## Problem

No two neighbouring cells are equal; outside the grid the value is -1. Return the position `[i, j]` of any element that is larger than its neighbours in all four directions.

**Example**
```
[[1,4],[3,2]]                      → [0,1] (or [1,0])
[[10,20,15],[21,30,14],[7,16,32]]  → [1,1] (or [2,2])
```

**Constraints**
* `1 <= m, n <= 500`

## Approach: Binary search over the columns

> The largest element of the middle column shows on which side a peak must exist.

**Follow the larger neighbour.** Take the maximum of the middle column. It already beats its neighbours above and below. If the right neighbour is larger, there is a peak on the right: the largest element of the right half is at least that neighbour and larger than everything in the middle column. The same holds on the left. Otherwise it is a peak itself.

* Time: **O(m log n)** — a column scan per halving.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1901/v2/PeakInGrid.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1901/v2/PeakInGridTest.java` | JUnit 6 tests |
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

* [v1-climb-to-a-larger-neighbour](../v1-climb-to-a-larger-neighbour/README.md): Climb to a larger neighbour (`O(m · n)` time, `O(1)` space)

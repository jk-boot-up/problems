# 1631. Path With Minimum Effort — v1: Binary search with a flood

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Shortest Path &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/path-with-minimum-effort/)

## Problem

In a grid of heights, a route goes from the top-left to the bottom-right, moving up/down/left/right. Its **effort** is the largest absolute
height difference between two consecutive cells. Return the minimum effort.

**Example**
```
[[1,2,2],[3,8,2],[5,3,5]] → 2
[[1,2,3],[3,8,4],[5,3,5]] → 1
```

**Constraints**
* `1 <= rows, cols <= 100`, `1 <= heights <= 10^6`

## Approach: Binary search with a flood

> Guess the largest allowed step and test whether the goal can be reached.

**Yes or no question.** With a higher limit, more cells can be reached, so the smallest working limit is found by binary search. Each test is a simple search that only takes steps up to the limit.

* Time: **O(m · n · log H)** — `H` is the largest height; each test visits every cell at most once.
* Space: **O(m · n)** — marks and stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1631/v1/PathWithMinimumEffort.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1631/v1/PathWithMinimumEffortTest.java` | JUnit 6 tests |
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

* [v2-dijkstra-on-the-max-edge](../v2-dijkstra-on-the-max-edge/README.md): Dijkstra on the max edge (`O(mn log(mn))` time, `O(mn)` space)

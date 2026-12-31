# 1368. Minimum Cost to Make at Least One Valid Path in a Grid — v2: 0-1 breadth-first search

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Shortest Path &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid/)

## Problem

Each cell has an arrow: 1 right, 2 left, 3 down, 4 up. Changing the arrow of a cell costs 1. Return the smallest cost so that following the arrows from the top-left cell leads to the bottom-right one.

**Example**
```
[[1,1,1,1],[2,2,2,2],[1,1,1,1],[2,2,2,2]] → 3
[[1,1,3],[3,2,2],[1,1,4]]                 → 0
[[1,2],[4,3]]                             → 1
```

**Constraints**
* `1 <= m, n <= 100`

## Approach: 0-1 breadth-first search

> Following the arrow is free, any other direction costs 1; free moves go to the front of the queue.

**Weights 0 and 1.** This is a shortest path problem with edges of cost 0 and 1. A deque replaces the heap: neighbours reached for free are added at the front, others at the back, so the cells come out in the order of their cost.

* Time: **O(m · n)** — each cell is finished once, with four edges.
* Space: **O(m · n)** — costs and deque.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1368/v2/MinCostValidPath.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1368/v2/MinCostValidPathTest.java` | JUnit 6 tests |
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

* [v1-dijkstra-with-a-heap](../v1-dijkstra-with-a-heap/README.md): Dijkstra with a heap (`O(m · n · log(m · n))` time, `O(m · n)` space)

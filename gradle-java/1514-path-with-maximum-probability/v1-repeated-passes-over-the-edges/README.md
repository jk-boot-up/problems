# 1514. Path with Maximum Probability — v1: Repeated passes over the edges

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Shortest Path &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/path-with-maximum-probability/)

## Problem

An undirected graph has `n` nodes; edge `edges[i]` succeeds with probability `succProb[i]`. Return the highest probability of a path from
`start` to `end` (the product of its edges), or 0 if there is none.

**Example**
```
n = 3, edges = [[0,1],[1,2],[0,2]], succProb = [0.5,0.5,0.2], start = 0, end = 2 → 0.25
n = 3, edges = [[0,1],[1,2],[0,2]], succProb = [0.5,0.5,0.3], start = 0, end = 2 → 0.3
```

**Constraints**
* `2 <= n <= 10^4`, up to `2 * 10^4` edges, `0 <= succProb[i] <= 1`

## Approach: Repeated passes over the edges

> Improve the probabilities along all edges until nothing changes.

**Bellman–Ford.** After `i` passes, the best ways with up to `i` edges are known. A best way visits no node twice, so `n - 1` passes are enough. Usually, the loop ends much earlier.

* Time: **O(V · E)** — up to `V - 1` passes over all edges.
* Space: **O(V)** — one probability per node.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1514/v1/MaxProbabilityPath.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1514/v1/MaxProbabilityPathTest.java` | JUnit 6 tests |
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

* [v2-dijkstra-with-a-max-heap](../v2-dijkstra-with-a-max-heap/README.md): Dijkstra with a max-heap (`O((V + E) log V)` time, `O(V + E)` space)

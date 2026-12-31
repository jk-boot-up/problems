# 2608. Shortest Cycle in a Graph — v1: Leave out each edge

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-cycle-in-a-graph/)

## Problem

Return the length of the shortest cycle in an undirected graph, or `-1` if there is none.

**Example**
```
n = 7, [[0,1],[1,2],[2,0],[3,4],[4,5],[5,6],[6,3]] → 3
n = 4, [[0,1],[0,2]]                               → -1
```

**Constraints**
* up to `1000` vertices and edges

## Approach: Leave out each edge

> The shortest cycle through an edge is this edge plus the shortest other way between its ends.

**One edge after the other.** Ignore the edge `(a, b)` and search the shortest way from `a` to `b`. Together with the edge, it forms a cycle.

* Time: **O(m · (n + m))** — one search per edge.
* Space: **O(n + m)** — lists, distances and queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2608/v1/ShortestCycle.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2608/v1/ShortestCycleTest.java` | JUnit 6 tests |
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

* [v2-breadth-first-search-from-each-vertex](../v2-breadth-first-search-from-each-vertex/README.md): Breadth-first search from each vertex (`O(n · (n + m))` time, `O(n + m)` space)

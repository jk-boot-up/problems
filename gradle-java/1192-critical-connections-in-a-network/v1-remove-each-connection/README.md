# 1192. Critical Connections in a Network — v1: Remove each connection

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/critical-connections-in-a-network/)

## Problem

`n` servers form a connected network. A connection is critical if removing it cuts some server off from another. Return all critical connections in any order.

**Example**
```
n = 4, [[0,1],[1,2],[2,0],[1,3]] → [[1,3]]
n = 2, [[0,1]]                   → [[0,1]]
```

**Constraints**
* `2 <= n <= 10^5`, up to `10^5` connections

## Approach: Remove each connection

> Leave out one edge at a time and check whether the network is still connected.

**Direct test.** For each edge, run a graph search without it. If not every server is reached, the edge is critical.

* Time: **O(e · (n + e))** — one search per edge.
* Space: **O(n + e)** — adjacency lists.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1192/v1/CriticalConnections.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1192/v1/CriticalConnectionsTest.java` | JUnit 6 tests |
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

* [v2-tarjan-s-bridges](../v2-tarjan-s-bridges/README.md): Tarjan's bridges (`O(n + e)` time, `O(n + e)` space)

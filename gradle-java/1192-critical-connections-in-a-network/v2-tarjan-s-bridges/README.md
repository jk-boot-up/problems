# 1192. Critical Connections in a Network — v2: Tarjan's bridges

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

## Approach: Tarjan's bridges

> A tree edge is a bridge if nothing below it has a second way back up.

**Discovery time and lowest reach.** Number the nodes in DFS order. `low[u]` is the smallest number reachable from the subtree of `u` using at most one edge that is not in the DFS tree. For a tree edge `u → v`, `low[v] > order[u]` means the subtree of `v` cannot get back
to `u` or above without this edge: it is a bridge.

* Time: **O(n + e)** — one depth-first search.
* Space: **O(n + e)** — adjacency lists and recursion.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1192/v2/CriticalConnections.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1192/v2/CriticalConnectionsTest.java` | JUnit 6 tests |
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

* [v1-remove-each-connection](../v1-remove-each-connection/README.md): Remove each connection (`O(e · (n + e))` time, `O(n + e)` space)

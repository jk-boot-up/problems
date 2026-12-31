# 2493. Divide Nodes Into the Maximum Number of Groups — v1: All distances with Floyd-Warshall

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/divide-nodes-into-the-maximum-number-of-groups/)

## Problem

Divide the nodes `1 … n` into groups numbered from 1 so that every edge connects two groups with neighbouring numbers. Return the largest possible number of groups, or -1.

**Example**
```
n = 6, edges = [[1,2],[1,4],[1,5],[2,6],[2,3],[4,6]] → 4
n = 3, edges = [[1,2],[2,3],[3,1]]                   → -1
```

**Constraints**
* `1 <= n <= 500`, up to `10^4` edges; the graph need not be connected

## Approach: All distances with Floyd-Warshall

> The number of groups of a component is its largest distance plus 1.

**Distance matrix.** Compute the shortest distances between all pairs. If for some node both ends of an edge have the same distance from it, there is an odd cycle. The longest distance within a component plus 1 is its number of levels from the best start.

* Time: **O(n³)** — three loops, plus all edges for every node.
* Space: **O(n²)** — the matrix.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2493/v1/MaximumGroups.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2493/v1/MaximumGroupsTest.java` | JUnit 6 tests |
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

* [v2-bfs-from-every-node](../v2-bfs-from-every-node/README.md): BFS from every node (`O(n · (n + e))` time, `O(n + e)` space)

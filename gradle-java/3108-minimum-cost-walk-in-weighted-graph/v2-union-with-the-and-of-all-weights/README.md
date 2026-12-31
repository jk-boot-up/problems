# 3108. Minimum Cost Walk in Weighted Graph — v2: Union with the AND of all weights

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-walk-in-weighted-graph/)

## Problem

The cost of a walk is the bitwise AND of all its edge weights; edges and nodes may be repeated. For each query `[s, t]`, return the lowest cost of a walk from `s` to `t`, or -1 if none exists.

**Example**
```
n = 5, edges = [[0,1,7],[1,3,7],[1,2,1]], query = [[0,3],[3,4]] → [1,-1]
n = 3, edges = [[0,2,7],[0,1,15],[1,2,6],[1,2,1]], query = [[1,2]] → [0]
```

**Constraints**
* up to `10^5` nodes, edges and queries; `s != t`

## Approach: Union with the AND of all weights

> Edges may be repeated, so a walk can use every edge of its component; more ANDs never increase the cost.

**One value per component.** Visiting all edges of the component gives the AND of all its weights, and no walk can be below that. Union-find stores this value at the root: joining combines both values and the new weight; an edge within a component only adds its weight.

* Time: **O(n + e + q)** — practically; nearly constant time per operation.
* Space: **O(n)** — parents and values.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3108/v2/MinimumCostWalk.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3108/v2/MinimumCostWalkTest.java` | JUnit 6 tests |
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

* [v1-search-each-component](../v1-search-each-component/README.md): Search each component (`O(n + e + q)` time, `O(n + e)` space)

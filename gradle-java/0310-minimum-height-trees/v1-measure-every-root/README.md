# 310. Minimum Height Trees — v1: Measure every root

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-height-trees/)

## Problem

A tree with `n` nodes can be rooted at any node. Return all roots that give the smallest height.

**Example**
```
n = 4, [[1,0],[1,2],[1,3]]             → [1]
n = 6, [[3,0],[3,1],[3,2],[3,4],[5,4]] → [3,4]
```

**Constraints**
* `1 <= n <= 2 * 10^4`

## Approach: Measure every root

> Compute the height for each node as the root and keep the smallest.

**Brute force.** A depth-first search from every node gives its height.

* Time: **O(n²)** — one search per root.
* Space: **O(n)** — neighbour lists and recursion.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0310/v1/MinimumHeightTrees.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0310/v1/MinimumHeightTreesTest.java` | JUnit 6 tests |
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

* [v2-peel-leaves-to-the-centre](../v2-peel-leaves-to-the-centre/README.md): Peel leaves to the centre (`O(n)` time, `O(n)` space)

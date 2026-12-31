# 968. Binary Tree Cameras — v1: Tree DP with three costs

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-tree-cameras/)

## Problem

A camera on a node monitors that node, its parent and its children. Return the minimum number of cameras that monitor the whole tree.

**Example**
```
[0,0,null,0,0]                  → 1
[0,0,null,0,null,0,null,null,0] → 2
```

**Constraints**
* `1 <= number of nodes <= 1000`, every value is 0

## Approach: Tree DP with three costs

> For every node compute the cheapest cost with a camera here, covered without one, and left for the parent.

**Let the numbers decide.** For each subtree compute `cam` (camera at its root), `cov` (root covered from below) and `open` (everything below covered, root not).
`cam = 1 + min of all states of both children`; `open = cov(left) + cov(right)`; `cov` needs at least one child with a camera while the other is
itself covered or a camera. The answer is `min(cam, cov)` at the root.

* Time: **O(n)** — constant work per node.
* Space: **O(h)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0968/v1/BinaryTreeCameras.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0968/v1/BinaryTreeCamerasTest.java` | JUnit 6 tests |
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

* [v2-greedy-from-the-leaves](../v2-greedy-from-the-leaves/README.md): Greedy from the leaves (`O(n)` time, `O(h)` space)

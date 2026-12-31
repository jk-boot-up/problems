# 543. Diameter of Binary Tree — v1: Heights for every node

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/diameter-of-binary-tree/)

## Problem

Return the **diameter** of a binary tree: the number of edges on the longest path between any two nodes (it need not pass through the root).

**Example**
```
[1,2,3,4,5] → 3   (4 → 2 → 1 → 3 or 5 → 2 → 1 → 3)
```

**Constraints**
* `1 <= n <= 10^4`

## Approach: Heights for every node

> For each node, measure the height of both sides from the beginning.

**Brute force.** The longest path through a node has as many edges as both subtree heights together. Test every node as the highest point. The heights of deep nodes are computed again for each ancestor.

* Time: **O(n · h)** — each node is visited once per ancestor; O(n²) for a chain.
* Space: **O(h)** — recursion depth, `h` is the height.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0543/v1/DiameterOfBinaryTree.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0543/v1/DiameterOfBinaryTreeTest.java` | JUnit 6 tests |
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

* [v2-heights-with-a-running-best](../v2-heights-with-a-running-best/README.md): Heights with a running best (`O(n)` time, `O(h)` space)

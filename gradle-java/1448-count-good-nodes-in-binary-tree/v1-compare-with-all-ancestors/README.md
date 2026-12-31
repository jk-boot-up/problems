# 1448. Count Good Nodes in Binary Tree — v1: Compare with all ancestors

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-good-nodes-in-binary-tree/)

## Problem

A node is **good** if no node on the path from the root to it has a greater value. Return the number of good nodes.

**Example**
```
[3,1,4,3,null,1,5] → 4,   [3,3,null,4,2] → 3,   [1] → 1
```

**Constraints**
* `1 <= n <= 10^5`

## Approach: Compare with all ancestors

> Keep the way from the root and test each node against it.

**Direct translation.** A node is good if no node on the way is larger. The way changes by one node per step, but each test reads all of it. Only its maximum would be needed.

* Time: **O(n · h)** — one comparison per ancestor; O(n²) for a chain.
* Space: **O(h)** — the way and the recursion, up to `n`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1448/v1/CountGoodNodes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1448/v1/CountGoodNodesTest.java` | JUnit 6 tests |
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

* [v2-dfs-with-path-maximum](../v2-dfs-with-path-maximum/README.md): DFS with path maximum (`O(n)` time, `O(h)` space)
* [v3-stack-of-nodes-and-maxima](../v3-stack-of-nodes-and-maxima/README.md): Stack of nodes and maxima (`O(n)` time, `O(h)` space)

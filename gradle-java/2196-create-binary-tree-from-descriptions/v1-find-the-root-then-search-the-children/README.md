# 2196. Create Binary Tree From Descriptions — v1: Find the root, then search the children

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/create-binary-tree-from-descriptions/)

## Problem

Each `descriptions[i] = [parent, child, isLeft]` says that `child` is the left (1) or right (0) child of `parent`. All values are unique. Build the binary tree and return its root.

**Example**
```
[[20,15,1],[20,17,0],[50,20,1],[50,80,0],[80,19,1]] → [50,20,80,15,17,19]
[[1,2,1],[2,3,0],[3,4,1]]                           → [1,2,null,null,3,4]
```

**Constraints**
* up to `10^4` descriptions

## Approach: Find the root, then search the children

> Look for the root first, then find the children of each node by scanning the list.

**Top down.** The root is the parent that is no child. Building a node searches all descriptions for its children and builds them recursively. Without a map, every node costs a scan.

* Time: **O(n²)** — one scan per node.
* Space: **O(n)** — recursion depth for a chain.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2196/v1/TreeFromDescriptions.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2196/v1/TreeFromDescriptionsTest.java` | JUnit 6 tests |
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

* [v2-map-from-value-to-node](../v2-map-from-value-to-node/README.md): Map from value to node (`O(n)` time, `O(n)` space)

# 145. Binary Tree Postorder Traversal — v1: Recursion

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-tree-postorder-traversal/)

## Problem

Return the **postorder** traversal (left, right, node) of a binary tree's values.

**Example**
```
[1,null,2,3] → [3,2,1]
```

**Constraints**
* `0 <= n <= 100`

## Approach: Recursion

> Write the left side, the right side and then the node.

**Direct translation.** The definition of postorder is already the algorithm.

* Time: **O(n)** — one call per node.
* Space: **O(h)** — recursion depth, up to `n`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0145/v1/PostorderTraversal.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0145/v1/PostorderTraversalTest.java` | JUnit 6 tests |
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

* [v2-reversed-modified-preorder](../v2-reversed-modified-preorder/README.md): Reversed modified preorder (`O(n)` time, `O(h)` space)
* [v3-remember-the-last-written-node](../v3-remember-the-last-written-node/README.md): Remember the last written node (`O(n)` time, `O(h)` space)

# 1008. Construct Binary Search Tree from Preorder Traversal — v1: Insert one by one

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/construct-binary-search-tree-from-preorder-traversal/)

## Problem

Build the binary search tree that has the given preorder traversal (root, left subtree, right subtree).

**Example**
```
[8,5,1,7,10,12] → [8,5,10,1,7,null,12]
[1,3]           → [1,null,3]
```

**Constraints**
* up to `100` different values

## Approach: Insert one by one

> Insert each value into the search tree in the given order.

**Ordinary insertion.** The preorder lists every parent before its children, so inserting in this order recreates the same tree.

* Time: **O(n²)** — for a chain; O(n log n) for a balanced tree.
* Space: **O(1)** — besides the tree.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1008/v1/BstFromPreorder.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1008/v1/BstFromPreorderTest.java` | JUnit 6 tests |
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

* [v2-stack-of-open-ancestors](../v2-stack-of-open-ancestors/README.md): Stack of open ancestors (`O(n)` time, `O(n)` space)
* [v3-recursion-with-an-upper-bound](../v3-recursion-with-an-upper-bound/README.md): Recursion with an upper bound (`O(n)` time, `O(n)` space)

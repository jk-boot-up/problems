# 1028. Recover a Tree From Preorder Traversal — v2: Stack of the current path

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/recover-a-tree-from-preorder-traversal/)

## Problem

The string lists the nodes of a binary tree in preorder; each value has as many dashes in front of it as its depth. A single child is always a left child. Return the tree.

**Example**
```
"1-2--3--4-5--6--7"    → [1,2,5,3,4,6,7]
"1-2--3---4-5--6---7"  → [1,2,5,3,null,6,null,4,null,7]
```

**Constraints**
* `1 <= nodes <= 1000`

## Approach: Stack of the current path

> The number of dashes says how long the path to the parent is.

**Path as a stack.** For each node, read the dashes and the number. Pop the stack until its size equals the depth; then the top is the parent. The node becomes its left child, or the right one if the left place is taken.

* Time: **O(n)** — each character is read once; each node is pushed and popped at most once.
* Space: **O(h)** — the path, up to the height.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1028/v2/RecoverTree.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1028/v2/RecoverTreeTest.java` | JUnit 6 tests |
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

* [v1-recursion-with-a-position](../v1-recursion-with-a-position/README.md): Recursion with a position (`O(n)` time, `O(h)` space)

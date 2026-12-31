# 1008. Construct Binary Search Tree from Preorder Traversal — v2: Stack of open ancestors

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

## Approach: Stack of open ancestors

> Pop all smaller ancestors; the last one popped gets the new node as its right child.

**Iterative.** The stack holds nodes that can still get a right child. A smaller value becomes the left child of the top. A larger one belongs to the right of the last popped node.

* Time: **O(n)** — each node is pushed and popped once.
* Space: **O(n)** — the stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1008/v2/BstFromPreorder.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1008/v2/BstFromPreorderTest.java` | JUnit 6 tests |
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

* [v1-insert-one-by-one](../v1-insert-one-by-one/README.md): Insert one by one (`O(n²)` time, `O(1)` space)
* [v3-recursion-with-an-upper-bound](../v3-recursion-with-an-upper-bound/README.md): Recursion with an upper bound (`O(n)` time, `O(n)` space)

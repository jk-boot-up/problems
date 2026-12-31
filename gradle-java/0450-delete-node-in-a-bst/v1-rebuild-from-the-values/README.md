# 450. Delete Node in a BST — v1: Rebuild from the values

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/delete-node-in-a-bst/)

## Problem

Delete the node with value `key` from a BST (if present) and return the root of the still-valid BST.

**Example**
```
root = [5,3,6,2,4,null,7], key = 3 → [5,4,6,2,null,null,7]  (or [5,2,6,null,4,null,7])
```

**Constraints**
* `0 <= n <= 10^4`; values are unique.

## Approach: Rebuild from the values

> Read all values in order, leave out the key, and build a balanced tree.

**New tree.** An in-order walk returns the values sorted. The middle value of the rest becomes the root, and both halves become its subtrees. This is correct, but touches every node, although only one should disappear.

* Time: **O(n)** — read and build all nodes.
* Space: **O(n)** — the values and the new tree.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0450/v1/DeleteNodeInBST.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0450/v1/DeleteNodeInBSTTest.java` | JUnit 6 tests |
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

* [v2-recursive-delete-with-successor](../v2-recursive-delete-with-successor/README.md): Recursive delete with successor (`O(h)` time, `O(h)` space)

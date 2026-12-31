# 958. Check Completeness of a Binary Tree — v2: No node after a gap

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/check-completeness-of-a-binary-tree/)

## Problem

In a complete binary tree, every level except possibly the last is full, and the last one is filled from the left. Return whether the tree is complete.

**Example**
```
[1,2,3,4,5,6]      → true
[1,2,3,4,5,null,7] → false
```

**Constraints**
* `1 <= number of nodes <= 100`

## Approach: No node after a gap

> Read the tree level by level, including empty places; after the first gap, nothing may follow.

**Breadth-first with nulls.** Put missing children into the queue as well. When the first `null` comes out, all remaining entries must be `null` too.

* Time: **O(n)** — each node and each gap once.
* Space: **O(n)** — the queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0958/v2/CompleteTree.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0958/v2/CompleteTreeTest.java` | JUnit 6 tests |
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

* [v1-number-the-places](../v1-number-the-places/README.md): Number the places (`O(n)` time, `O(h)` space)

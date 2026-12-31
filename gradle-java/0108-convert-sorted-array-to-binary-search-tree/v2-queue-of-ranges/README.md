# 108. Convert Sorted Array to Binary Search Tree — v2: Queue of ranges

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Divide & Conquer &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/)

## Problem

Given a strictly increasing array `nums`, build a **height-balanced** BST (the depths of the two subtrees of every node differ by at
most one). Any valid answer is accepted.

**Example**
```
Input:  nums = [-10,-3,0,5,9]
Output: [0,-3,9,-10,null,5]   (one possible answer)
```

**Constraints**
* `1 <= nums.length <= 10^4`; strictly increasing.

## Approach: Queue of ranges

> Create the tree level by level without recursion.

**Iterative.** Each queue entry holds a node and the two borders of its range. The node gets the middle value; non-empty halves become new children with their own ranges.

* Time: **O(n)** — one step per node.
* Space: **O(n)** — the queue can hold half of all nodes.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0108/v2/SortedArrayToBST.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0108/v2/SortedArrayToBSTTest.java` | JUnit 6 tests |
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

* [v1-middle-element-as-root](../v1-middle-element-as-root/README.md): Middle element as root (`O(n)` time, `O(log n)` space)

# 109. Convert Sorted List to Binary Search Tree — v1: Find the middle each time

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Divide & Conquer &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree/)

## Problem

Convert a sorted singly linked list into a height-balanced BST.

**Example**
```
-10 → -3 → 0 → 5 → 9  →  [0,-3,9,-10,null,5]  (one valid answer)
```

**Constraints**
* `0 <= n <= 2 * 10^4`

## Approach: Find the middle each time

> Slow and fast pointers find the root of each part.

**Direct translation.** The middle node becomes the root. The part before it forms the left subtree, the part behind it the right one. Each part is walked through again to find its middle.

* Time: **O(n log n)** — all parts of one level have `n` nodes together, and there are `log n` levels.
* Space: **O(log n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0109/v1/SortedListToBST.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0109/v1/SortedListToBSTTest.java` | JUnit 6 tests |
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

* [v2-copy-the-values-first](../v2-copy-the-values-first/README.md): Copy the values first (`O(n)` time, `O(n)` space)
* [v3-in-order-simulation](../v3-in-order-simulation/README.md): In-order simulation (`O(n)` time, `O(log n)` space)

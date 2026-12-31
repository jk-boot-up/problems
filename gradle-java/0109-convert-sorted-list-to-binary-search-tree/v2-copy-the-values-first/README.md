# 109. Convert Sorted List to Binary Search Tree — v2: Copy the values first

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Divide & Conquer &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/convert-sorted-list-to-binary-search-tree/)

## Problem

Convert a sorted singly linked list into a height-balanced BST.

**Example**
```
-10 → -3 → 0 → 5 → 9  →  [0,-3,9,-10,null,5]  (one valid answer)
```

**Constraints**
* `0 <= n <= 2 * 10^4`

## Approach: Copy the values first

> With an array, the middle can be read directly.

**Index instead of walking.** Copy the list into an array. Then each root needs only constant time.

* Time: **O(n)** — copying and one step per node.
* Space: **O(n)** — the array.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0109/v2/SortedListToBST.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0109/v2/SortedListToBSTTest.java` | JUnit 6 tests |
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

* [v1-find-the-middle-each-time](../v1-find-the-middle-each-time/README.md): Find the middle each time (`O(n log n)` time, `O(log n)` space)
* [v3-in-order-simulation](../v3-in-order-simulation/README.md): In-order simulation (`O(n)` time, `O(log n)` space)

# 1339. Maximum Product of Splitted Binary Tree — v2: All subtree sums

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-product-of-splitted-binary-tree/)

## Problem

Remove one edge of a binary tree. Return the largest product of the sums of both parts, modulo `10^9 + 7` (first maximize, then take the remainder).

**Example**
```
[1,2,3,4,5,6]                   → 110   (11 · 10)
[1,null,2,3,4,null,null,5,6]    → 90    (15 · 6)
```

**Constraints**
* `2` to `5 * 10^4` nodes, values from `1` to `10^4`

## Approach: All subtree sums

> Removing the edge above a node separates exactly its subtree.

**One traversal, then compare.** A post-order traversal gives the sum of each subtree; the last one is the total. For each sum `p`, the other part has `total - p`. The largest product is at most about `6 · 10^16` and fits into a `long`.

* Time: **O(n)** — one traversal and one pass over the sums.
* Space: **O(n)** — the list of sums.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1339/v2/MaximumSplitProduct.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1339/v2/MaximumSplitProductTest.java` | JUnit 6 tests |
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

* [v1-sum-every-part-again](../v1-sum-every-part-again/README.md): Sum every part again (`O(n²)` time, `O(n)` space)

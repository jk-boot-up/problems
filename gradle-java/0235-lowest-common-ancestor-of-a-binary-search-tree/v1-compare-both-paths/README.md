# 235. Lowest Common Ancestor of a Binary Search Tree — v1: Compare both paths

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/)

## Problem

Given a BST and two of its nodes `p` and `q`, return their lowest common ancestor (a node is a descendant of itself).

**Example**
```
root = [6,2,8,0,4,7,9,null,null,3,5]: p = 2, q = 8 → 6;  p = 2, q = 4 → 2
```

**Constraints**
* `2 <= n <= 10^5`; values are unique; `p` and `q` exist.

## Approach: Compare both paths

> Collect the way to each node and find the last common entry.

**Two lists.** The search path from the root to a node is unique. Both paths begin equally; the last node they share is the lowest common ancestor.

* Time: **O(h)** — two paths; O(n) for a chain.
* Space: **O(h)** — both paths.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0235/v1/LowestCommonAncestorBST.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0235/v1/LowestCommonAncestorBSTTest.java` | JUnit 6 tests |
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

* [v2-walk-down-by-value](../v2-walk-down-by-value/README.md): Walk down by value (`O(h)` time, `O(1)` space)

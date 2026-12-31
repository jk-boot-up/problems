# 653. Two Sum IV - Input is a BST — v1: Search the partner in the tree

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Search Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/two-sum-iv-input-is-a-bst/)

## Problem

Return `true` if two different nodes of the BST have values summing to `k`.

**Example**
```
root = [5,3,6,2,4,null,7], k = 9 → true,   k = 28 → false
```

**Constraints**
* `1 <= n <= 10^4`

## Approach: Search the partner in the tree

> For each node, look up the missing number like in any search tree.

**Use the order.** The partner `k - val` is searched from the root. It must be another node, so a number cannot be its own partner.

* Time: **O(n · h)** — one search per node; O(n log n) in a balanced tree, O(n²) for a chain.
* Space: **O(h)** — recursion depth, up to `n`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0653/v1/TwoSumIV.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0653/v1/TwoSumIVTest.java` | JUnit 6 tests |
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

* [v2-dfs-with-a-seen-set](../v2-dfs-with-a-seen-set/README.md): DFS with a seen set (`O(n)` time, `O(n)` space)

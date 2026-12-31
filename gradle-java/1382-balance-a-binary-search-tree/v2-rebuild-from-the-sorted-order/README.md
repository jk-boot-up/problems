# 1382. Balance a Binary Search Tree — v2: Rebuild from the sorted order

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/balance-a-binary-search-tree/)

## Problem

Return a balanced binary search tree with the same values: the depths of the two subtrees of each node differ by at most 1. Any such tree is accepted.

**Example**
```
[1,null,2,null,3,null,4] → for example [2,1,3,null,null,null,4]
[2,1,3]                  → [2,1,3]
```

**Constraints**
* `1` to `10^4` nodes

## Approach: Rebuild from the sorted order

> The in-order traversal is sorted; always take the middle node as the root.

**Two steps.** Collect the nodes in sorted order. Then the middle node of a range becomes the root, and both halves are built in the same way. Their sizes differ by at most one, so their depths do too. The nodes are reused.

* Time: **O(n)** — each node once per step.
* Space: **O(n)** — the list of nodes.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1382/v2/BalanceTree.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1382/v2/BalanceTreeTest.java` | JUnit 6 tests |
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

* [v1-rotations-only](../v1-rotations-only/README.md): Rotations only (`O(n)` time, `O(1)` space)

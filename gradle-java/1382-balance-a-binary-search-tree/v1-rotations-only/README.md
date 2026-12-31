# 1382. Balance a Binary Search Tree — v1: Rotations only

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

## Approach: Rotations only

> Turn the tree into a chain, then fold the chain several times (Day–Stout–Warren).

**In place.** Right rotations remove all left children until only a chain to the right is left. Then left rotations at every second node fold it: first so often that the lowest level gets its remaining nodes, then with half the count each time. No recursion and no list are needed.

* Time: **O(n)** — each phase needs fewer than `n` rotations.
* Space: **O(1)** — a few pointers.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1382/v1/BalanceTree.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1382/v1/BalanceTreeTest.java` | JUnit 6 tests |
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

* [v2-rebuild-from-the-sorted-order](../v2-rebuild-from-the-sorted-order/README.md): Rebuild from the sorted order (`O(n)` time, `O(n)` space)

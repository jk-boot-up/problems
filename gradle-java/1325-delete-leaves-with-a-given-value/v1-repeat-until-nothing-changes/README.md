# 1325. Delete Leaves With a Given Value — v1: Repeat until nothing changes

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/delete-leaves-with-a-given-value/)

## Problem

Delete every leaf whose value is `target`. If deleting leaves turns a parent into a target-valued leaf, delete it too, and so on.

**Example**
```
[1,2,3,2,null,2,4], target = 2 → [1,null,3,null,4]
[1,3,3,3,2],        target = 3 → [1,3,null,null,2]
[1,2,null,2,null,2], target = 2 → [1]
```

**Constraints**
* `1 <= n <= 3000`

## Approach: Repeat until nothing changes

> Remove all matching leaves of the current tree and begin again.

**Direct translation.** A pass looks at a node before its children, so a node that becomes a leaf by a deletion is found in the next pass only. Looking at the children first needs a single pass.

* Time: **O(n · h)** — one pass per level in the worst case; O(n²) for a chain.
* Space: **O(h)** — recursion depth, up to `n`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1325/v1/DeleteLeavesWithValue.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1325/v1/DeleteLeavesWithValueTest.java` | JUnit 6 tests |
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

* [v2-post-order-pruning](../v2-post-order-pruning/README.md): Post-order pruning (`O(n)` time, `O(h)` space)

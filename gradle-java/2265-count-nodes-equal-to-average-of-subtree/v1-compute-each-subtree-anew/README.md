# 2265. Count Nodes Equal to Average of Subtree — v1: Compute each subtree anew

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-nodes-equal-to-average-of-subtree/)

## Problem

Return how many nodes have a value equal to the average of all values in their subtree (rounded down, the node included).

**Example**
```
[4,8,5,0,1,null,6] → 5
[1]                → 1
```

**Constraints**
* `1 <= number of nodes <= 1000`

## Approach: Compute each subtree anew

> For every node, add up its whole subtree separately.

**Two recursions.** Simple, but the lower nodes are added again for each node above them.

* Time: **O(n · h)** — each node is added once per ancestor; O(n²) for a chain.
* Space: **O(h)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2265/v1/AverageOfSubtree.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2265/v1/AverageOfSubtreeTest.java` | JUnit 6 tests |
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

* [v2-sum-and-size-from-below](../v2-sum-and-size-from-below/README.md): Sum and size from below (`O(n)` time, `O(h)` space)

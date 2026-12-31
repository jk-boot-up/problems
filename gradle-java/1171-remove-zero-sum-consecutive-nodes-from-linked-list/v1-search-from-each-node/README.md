# 1171. Remove Zero Sum Consecutive Nodes from Linked List — v1: Search from each node

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-zero-sum-consecutive-nodes-from-linked-list/)

## Problem

Repeatedly delete consecutive nodes whose sum is 0 until there are none. Return the head of the remaining list; any valid result is accepted.

**Example**
```
[1,2,-3,3,1]  → [3,1]
[1,2,3,-3,4]  → [1,2,4]
[1,2,3,-3,-2] → [1]
```

**Constraints**
* up to `1000` nodes

## Approach: Search from each node

> From each node, look for the farthest end of a sum of 0 and skip it.

**Two loops.** For each node, add up the following values. Whenever the sum becomes 0, link past everything seen so far, then keep looking for a longer one.

* Time: **O(n²)** — a scan for each remaining node.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1171/v1/RemoveZeroSumNodes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1171/v1/RemoveZeroSumNodesTest.java` | JUnit 6 tests |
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

* [v2-last-node-for-each-prefix-sum](../v2-last-node-for-each-prefix-sum/README.md): Last node for each prefix sum (`O(n)` time, `O(n)` space)

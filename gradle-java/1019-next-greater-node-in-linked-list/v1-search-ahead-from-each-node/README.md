# 1019. Next Greater Node In Linked List — v1: Search ahead from each node

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/next-greater-node-in-linked-list/)

## Problem

For each node of a linked list, find the value of the first later node with a strictly larger value, or 0.

**Example**
```
[2,1,5]     → [5,5,0]
[2,7,4,3,5] → [7,0,5,5,0]
```

**Constraints**
* up to `10^4` nodes

## Approach: Search ahead from each node

> For every node, follow the list until a larger value appears.

**Two pointers.** Only the list itself is used. The first pass measures the length for the result.

* Time: **O(n²)** — a falling list is searched to the end each time.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1019/v1/NextLargerNodes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1019/v1/NextLargerNodesTest.java` | JUnit 6 tests |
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

* [v2-waiting-nodes-on-a-stack](../v2-waiting-nodes-on-a-stack/README.md): Waiting nodes on a stack (`O(n)` time, `O(n)` space)

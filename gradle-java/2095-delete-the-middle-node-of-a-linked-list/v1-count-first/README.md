# 2095. Delete the Middle Node of a Linked List — v1: Count first

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/delete-the-middle-node-of-a-linked-list/)

## Problem

Delete the middle node (index `⌊n/2⌋`, 0-based) of a linked list and return the head.

**Example**
```
1→3→4→7→1→2→6 becomes 1→3→4→1→2→6,   1→2→3→4 becomes 1→2→4,   2→1 becomes 2
```

**Constraints**
* `1 <= n <= 10^5`

## Approach: Count first

> Count the nodes and walk to the one before the middle.

**Two passes.** The middle is at index `n / 2`, so `n / 2 - 1` steps lead to its predecessor. A list with one node becomes empty.

* Time: **O(n)** — one and a half passes.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2095/v1/DeleteMiddleNode.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2095/v1/DeleteMiddleNodeTest.java` | JUnit 6 tests |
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

* [v2-slow-and-fast-pointers](../v2-slow-and-fast-pointers/README.md): Slow and fast pointers (`O(n)` time, `O(1)` space)

# 876. Middle of the Linked List — v1: Count first

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/middle-of-the-linked-list/)

## Problem

Return the middle node of a linked list; with two middle nodes, return the second.

**Example**
```
1→2→3→4→5 → node 3,   1→2→3→4→5→6 → node 4
```

**Constraints**
* `1 <= n <= 100`

## Approach: Count first

> Count the nodes, then walk half of the way again.

**Two passes.** The middle is at index `n / 2`; for an even length, this is the second middle node, as required.

* Time: **O(n)** — one and a half passes.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0876/v1/MiddleOfLinkedList.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0876/v1/MiddleOfLinkedListTest.java` | JUnit 6 tests |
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

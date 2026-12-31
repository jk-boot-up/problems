# 430. Flatten a Multilevel Doubly Linked List — v2: Insert child lists on the way

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/flatten-a-multilevel-doubly-linked-list/)

## Problem

A doubly linked list may have child lists, which may have children too. Bring all nodes to one level: a child list follows directly after its parent node. Return the head; all child pointers must be null.

**Example**
```
1-2-3-4-5-6, child of 3: 7-8-9-10, child of 8: 11-12
→ 1-2-3-7-8-11-12-9-10-4-5-6
```

**Constraints**
* up to `1000` nodes

## Approach: Insert child lists on the way

> At a node with a child, put the child list between the node and its successor, then simply go on.

**In place.** Walk along the list. When a node has a child, find the tail of the child list, connect it with the node's successor, and connect the node with the child. The walk then passes through the inserted nodes and finds deeper children by itself.

* Time: **O(n)** — each node is passed once by the walk and at most once when looking for a tail.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0430/v2/FlattenMultilevelList.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0430/v2/FlattenMultilevelListTest.java` | JUnit 6 tests |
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

* [v1-depth-first-with-a-stack](../v1-depth-first-with-a-stack/README.md): Depth-first with a stack (`O(n)` time, `O(n)` space)

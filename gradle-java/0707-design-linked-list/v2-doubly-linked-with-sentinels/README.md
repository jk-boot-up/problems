# 707. Design Linked List — v2: Doubly linked with sentinels

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-linked-list/)

## Problem

Implement a list without library classes: `get(index)` (or -1), `addAtHead`, `addAtTail`, `addAtIndex(index, val)` (insert before this index; at the end if `index` equals the length; ignore larger ones), `deleteAtIndex(index)`.

**Example**
```
addAtHead(1), addAtTail(3), addAtIndex(1, 2) → 1, 2, 3
get(1) → 2, deleteAtIndex(1), get(1) → 3
```

**Constraints**
* up to `2000` calls

## Approach: Doubly linked with sentinels

> Two dummy nodes at the ends remove all special cases; walk from the closer end.

**Every node has two neighbours.** With sentinels before the head and behind the tail, inserting and removing always look the same. A helper finds the node at an index from the nearer end; index `size` is the sentinel at the end, so inserting before it appends.

* Time: **O(n)** — per access by index, at most `n / 2` steps; O(1) at both ends.
* Space: **O(n)** — the nodes.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0707/v2/MyLinkedList.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0707/v2/MyLinkedListTest.java` | JUnit 6 tests |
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

* [v1-singly-linked](../v1-singly-linked/README.md): Singly linked (`O(n)` time, `O(n)` space)

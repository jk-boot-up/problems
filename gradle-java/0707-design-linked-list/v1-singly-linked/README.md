# 707. Design Linked List — v1: Singly linked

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

## Approach: Singly linked

> One pointer per node and one sentinel in front of the head.

**Find the node before.** Inserting and deleting change the pointer of the previous node; the sentinel makes sure that there always is one. Appending needs a walk through the whole list.

* Time: **O(n)** — per access, also at the tail; O(1) at the head.
* Space: **O(n)** — the nodes, with one pointer each.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0707/v1/MyLinkedList.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0707/v1/MyLinkedListTest.java` | JUnit 6 tests |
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

* [v2-doubly-linked-with-sentinels](../v2-doubly-linked-with-sentinels/README.md): Doubly linked with sentinels (`O(n)` time, `O(n)` space)

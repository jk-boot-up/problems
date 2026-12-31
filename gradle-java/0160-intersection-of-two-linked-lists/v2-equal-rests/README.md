# 160. Intersection of Two Linked Lists — v2: Equal rests

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/intersection-of-two-linked-lists/)

## Problem

Two singly linked lists may merge into a shared tail. Return the first shared **node**, or `null` if they do not intersect. Do not modify
the lists.

**Example**
```
A: 4 → 1 ↘
            8 → 4 → 5
B: 5 → 6 → 1 ↗          → the node with value 8
```

**Constraints**
* `1 <= m, n <= 3 * 10^4`

**Follow-up:** O(m + n) time and O(1) memory.

## Approach: Equal rests

> Skip the extra nodes of the longer list, then walk together.

**Compare the lengths.** From the intersection on, both lists are equally long. If the longer list starts later by the difference, both pointers arrive there at the same time.

* Time: **O(m + n)** — two passes over each list.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0160/v2/IntersectionOfTwoLists.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0160/v2/IntersectionOfTwoListsTest.java` | JUnit 6 tests |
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

* [v1-remember-the-nodes](../v1-remember-the-nodes/README.md): Remember the nodes (`O(m + n)` time, `O(m)` space)
* [v3-switching-pointers](../v3-switching-pointers/README.md): Switching pointers (`O(m + n)` time, `O(1)` space)

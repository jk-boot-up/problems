# 3217. Delete Nodes From Linked List Present in Array — v2: Set and dummy node

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/delete-nodes-from-linked-list-present-in-array/)

## Problem

Remove all nodes whose value occurs in `nums` from the linked list and return its head. At least one node remains.

**Example**
```
nums = [1,2,3], [1,2,3,4,5] → [4,5]
nums = [1], [1,2,1,2,1,2]   → [2,2,2]
```

**Constraints**
* up to `10^5` numbers and nodes

## Approach: Set and dummy node

> A set answers whether a value must go; a dummy node makes the head a normal case.

**Look ahead.** `node` is always the last node that stays. If the value behind it is in the set, skip that node by changing the link; otherwise, move on.

* Time: **O(n + m)** — `m` numbers for the set, `n` nodes.
* Space: **O(m)** — the set.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3217/v2/DeleteNodesInArray.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3217/v2/DeleteNodesInArrayTest.java` | JUnit 6 tests |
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

* [v1-search-in-the-array](../v1-search-in-the-array/README.md): Search in the array (`O(n · m)` time, `O(1)` space)

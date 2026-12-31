# 1171. Remove Zero Sum Consecutive Nodes from Linked List — v2: Last node for each prefix sum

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

## Approach: Last node for each prefix sum

> Two equal prefix sums enclose nodes with the sum 0; link the first directly behind the last.

**Two passes.** First, store for each prefix sum the *last* node where it occurs; later nodes overwrite earlier ones. Second, walk again from a dummy node: from a node with prefix sum `s`, everything up to the last node with the same `s` sums to 0, so link behind that node.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the map.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1171/v2/RemoveZeroSumNodes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1171/v2/RemoveZeroSumNodesTest.java` | JUnit 6 tests |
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

* [v1-search-from-each-node](../v1-search-from-each-node/README.md): Search from each node (`O(n²)` time, `O(1)` space)

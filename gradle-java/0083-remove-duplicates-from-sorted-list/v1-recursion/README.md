# 83. Remove Duplicates from Sorted List — v1: Recursion

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-duplicates-from-sorted-list/)

## Problem

Given the head of a sorted linked list, delete duplicates so that each value appears once.

**Example**
```
[1,1,2]     → [1,2]
[1,1,2,3,3] → [1,2,3]
```

**Constraints**
* up to 300 nodes

## Approach: Recursion

> Clean the rest of the list first, then drop the head if it repeats.

**Trust the rest.** After the recursive call, the list behind the head has no duplicates. If its first value equals the head's, the head is not needed.

* Time: **O(n)** — one call per node.
* Space: **O(n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0083/v1/DeduplicateSortedList.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0083/v1/DeduplicateSortedListTest.java` | JUnit 6 tests |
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

* [v2-skip-equal-neighbours](../v2-skip-equal-neighbours/README.md): Skip equal neighbours (`O(n)` time, `O(1)` space)

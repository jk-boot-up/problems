# 81. Search in Rotated Sorted Array II — v1: Linear search

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/search-in-rotated-sorted-array-ii/)

## Problem

A sorted array, possibly with **duplicates**, was rotated. Return `true` if `target` is in it.

**Example**
```
nums = [2,5,6,0,0,1,2]: target 0 → true, target 3 → false
```

**Constraints**
* `1 <= nums.length <= 5000`

**Follow-up:** duplicates can make the worst case linear — why?

## Approach: Linear search

> Look at every number.

**One pass.** With many equal numbers, even the binary search needs linear time in the worst case, so this simple search is not worse there.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0081/v1/SearchRotatedArrayII.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0081/v1/SearchRotatedArrayIITest.java` | JUnit 6 tests |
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

* [v2-binary-search-with-duplicate-skipping](../v2-binary-search-with-duplicate-skipping/README.md): Binary search with duplicate skipping (`O(n)` time, `O(1)` space)

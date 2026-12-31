# 1752. Check if Array Is Sorted and Rotated — v1: Try every rotation

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/check-if-array-is-sorted-and-rotated/)

## Problem

Return `true` if `nums` is a non-decreasing array rotated by any number of positions (also zero).

**Example**
```
[3,4,5,1,2] → true
[2,1,3,4]   → false
[1,2,3]     → true
```

**Constraints**
* `1 <= nums.length <= 100`

## Approach: Try every rotation

> Check for each starting position whether the array is sorted from there.

**Brute force.** For every start, compare `n - 1` neighbours going around the circle.

* Time: **O(n²)** — `n` starts.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1752/v1/SortedAndRotated.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1752/v1/SortedAndRotatedTest.java` | JUnit 6 tests |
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

* [v2-count-the-drops](../v2-count-the-drops/README.md): Count the drops (`O(n)` time, `O(1)` space)
